"""Checks of a draft BEFORE anybody sees it. Input is the raw model text, still with placeholders."""

import json
import re
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

from app.guardrails.actions import false_actions
from app.guardrails.grounding import Claim, extract_claims, sentences, sources_of, ungrounded, without_sources
from app.guardrails.input import detect_language
from app.guardrails.pii import PLACEHOLDER_RE, RegexPIIDetector, value_key

_WORD = re.compile(r"\w+")
LEAK_WORDS = 8  # this many words in a row copied from our instructions = a leak
_TOXIC = re.compile(r"\b(?:idiots?|stupid|moron|dumb|shut up|garbage|pathetic|дур(?:ень|ні|ний)|ідіот\w*|тупий|заткн\w+"
                    r"|idioot|idioten|dom(?:me|kop)|hou je mond|waardeloos)\b", re.I)
_LANGUAGE_MIN_CHARS = 60  # shorter text does not show its language reliably


def _ngrams(text: str, n: int) -> set[tuple[str, ...]]:
    words = _WORD.findall(text.lower())
    return {tuple(words[i:i + n]) for i in range(len(words) - n + 1)}


@dataclass(frozen=True)
class Policy:
    text: str                        # goes into the prompt
    claims: dict[str, list[Claim]]   # section id → numbers that stand in it


@lru_cache
def load_policy(path: str) -> Policy:
    sections = json.loads(Path(path).read_text(encoding="utf-8"))["sections"]
    texts = {s["id"]: f"§{s['id']} {s['title']}\n" + "\n".join(f"- {f}" for f in s["facts"]) for s in sections}
    return Policy("\n\n".join(texts.values()), {i: extract_claims(t) for i, t in texts.items()})


class DraftChecker:
    """Holds what stays the same for one ticket; check() can be called on a growing text."""

    def __init__(self, source: str, placeholders: set[str], policy: Policy, instructions: str, language: str):
        self.source, self.placeholders, self.language = source, placeholders, language
        self.policy, self.ticket_claims = policy, extract_claims(source)
        self.secret = _ngrams(instructions, LEAK_WORDS) - _ngrams(policy.text, LEAK_WORDS) - _ngrams(source, LEAK_WORDS)
        self._pii = RegexPIIDetector()
        self._known = {(s.type, value_key(s.type, s.value)) for s in self._pii.detect(source)}

    def check(self, text: str) -> list[str]:
        """Violations in plain words: they go back to the model as feedback and to the agent as the reason."""
        out = []
        for sentence in sentences(text):
            cited = sources_of(sentence)
            out += [f"policy section §{i} does not exist" for i in cited if i not in self.policy.claims]
            allowed = [c for i in cited for c in self.policy.claims.get(i, [])]
            where = "§" + ", §".join(cited) if cited else "the policy, no section is named"
            out += [f"{c.value:g} {c.unit} is not in {where}"
                    for c in ungrounded(extract_claims(without_sources(sentence)), allowed, self.ticket_claims)]
        out += [f'says something is already done: "{a}", but a draft cannot have done anything; write what will happen '
                f"next or what a colleague will do" for a in false_actions(without_sources(text))]
        for ph in sorted({m.group() for m in PLACEHOLDER_RE.finditer(text)} - self.placeholders):
            out.append(f"placeholder that is not in this ticket: {ph}")
        for s in self._pii.detect(text):  # the model never saw real data, so any it writes is invented or foreign
            if (s.type, value_key(s.type, s.value)) not in self._known:
                out.append(f"personal data that is not in this ticket ({s.type})")
        if _ngrams(without_sources(text), LEAK_WORDS) & self.secret:
            out.append("repeats internal instructions")
        if _TOXIC.search(text):
            out.append("rude wording")
        expected = self.language if self.language in ("uk", "nl") else "en"
        if len(text) >= _LANGUAGE_MIN_CHARS and detect_language(text) != expected:
            out.append(f"wrong language, must be {expected}")
        return out
