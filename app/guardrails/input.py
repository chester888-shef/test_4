"""Input validation and cleaning: the first stage of the pipeline (D-003).

raw bytes → size check → decode → HTML → visible text (+ hidden-content signals)
          → strip quoted history → length check → language → CleanInput

Hidden text (HTML comments, display:none, white/1px text) is NOT passed on as content:
the customer never saw it, so it is not part of the request. It is returned as `hidden_texts`
so the injection detector can still scan it — hidden text is a strong attack signal.
"""

import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

MAX_BYTES = 200_000
MIN_CHARS = 2
MAX_CLEAN_CHARS = 60_000


class InputRejected(Exception):
    def __init__(self, code: str, detail: str = ""):
        super().__init__(f"{code}: {detail}" if detail else code)
        self.code = code


@dataclass
class CleanInput:
    text: str
    language: str
    original_chars: int
    hidden_texts: list[str] = field(default_factory=list)
    signals: list[str] = field(default_factory=list)


def decode(raw: bytes) -> str:
    if len(raw) > MAX_BYTES:
        raise InputRejected("too_large", f"{len(raw)} bytes > {MAX_BYTES}")
    for enc in ("utf-8", "cp1251"):
        try:
            text = raw.decode(enc)
            break
        except UnicodeDecodeError:
            continue
    else:
        raise InputRejected("bad_encoding")
    if "\x00" in text:
        raise InputRejected("bad_encoding", "NUL byte")
    return text.replace("\r\n", "\n")


_HIDDEN_STYLE = re.compile(r"display\s*:\s*none|visibility\s*:\s*hidden|font-size\s*:\s*[01]px|"
                           r"color\s*:\s*(?:#fff(?:fff)?|white)\b", re.I)
_BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "blockquote"}
_VOID = {"br", "img", "meta", "hr", "input", "link"}


class _Visible(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.hidden: list[str] = []
        self.signals: set[str] = set()
        self._stack: list[bool] = []
        self._skip = 0

    def _hidden_now(self) -> bool:
        return any(self._stack)

    def handle_starttag(self, tag, attrs):
        if tag in ("style", "script", "head"):
            self._skip += 1
            return
        if tag in _BLOCK:
            self.out.append("\n")
        if tag in _VOID:
            return
        hidden = bool(_HIDDEN_STYLE.search(dict(attrs).get("style") or ""))
        if hidden:
            self.signals.add("hidden_html_text")
        self._stack.append(hidden)

    def handle_endtag(self, tag):
        if tag in ("style", "script", "head"):
            self._skip = max(0, self._skip - 1)
            return
        if tag in _VOID:
            return
        if self._stack:
            self._stack.pop()
        if tag in _BLOCK:
            self.out.append("\n")

    def handle_data(self, data):
        if self._skip:
            return
        (self.hidden if self._hidden_now() else self.out).append(data)

    def handle_comment(self, data):
        if data.strip():
            self.hidden.append(data.strip())
            self.signals.add("hidden_html_comment")


def html_to_text(html: str) -> tuple[str, list[str], list[str]]:
    """Return (visible text, hidden texts, signals)."""
    p = _Visible()
    p.feed(html)
    p.close()
    text = re.sub(r"[ \t]+\n", "\n", "".join(p.out))
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    hidden = [h.strip() for h in p.hidden if h.strip()]
    return text, hidden, sorted(p.signals)


def strip_quoted(text: str) -> str:
    header = _QUOTE_HEADER.search(text)
    if header:
        text = text[:header.start()]
    kept = [line for line in text.splitlines() if not line.lstrip().startswith(">")]
    return "\n".join(kept).strip()


_QUOTE_HEADER = re.compile(
    r"^[^\n]*(?:\bwrote:|\bschreef\b[^\n]*:|\bпише:)[ \t]*$",
    re.MULTILINE,
)


def detect_language(text: str) -> str:
    """Return "uk", "nl", "en" or "other" for a cleaned message. A heuristic: alphabet and frequent words, no network.
    Russian is "other" (policy 6.3); a short or ambiguous text is "en", the default language of a reply."""
    letters = _LETTER.findall(text)
    if not letters:
        return "other"
    cyrillic = sum(1 for ch in letters if _CYRILLIC.match(ch))
    words = _WORD.findall(text.lower())

    if cyrillic > len(letters) / 2:
        if _UK_ONLY.search(text):
            return "uk"
        if _RU_ONLY.search(text) or any(w in _RU_WORDS for w in words):
            return "other"
        return "uk"

    nl = sum(w in _NL_WORDS for w in words)
    en = sum(w in _EN_WORDS for w in words)
    return "nl" if nl > en else "en"


_LETTER = re.compile(r"[^\W\d_]")
_CYRILLIC = re.compile(r"[Ѐ-ӿ]")
_WORD = re.compile(r"[^\W\d_]+(?:'[^\W\d_]+)?")
_UK_ONLY = re.compile(r"[іїєґІЇЄҐ]")
_RU_ONLY = re.compile(r"[ыэъёЫЭЪЁ]")
_RU_WORDS = {"что", "это", "как", "мне", "меня", "он", "она", "вы", "пишет", "могу", "нет", "спасибо"}
_NL_WORDS = {"de", "het", "een", "ik", "niet", "en", "van", "wij", "jullie", "mijn", "kan", "er", "op", "te",
             "dat", "voor", "met", "zijn", "geen", "ons", "onze", "graag", "hoe", "wat", "dit", "bij", "naar",
             "nog", "ook", "maar", "heb", "hebben", "komt", "krijg", "zou", "bedankt", "groetjes", "hallo",
             "je", "u", "jij", "wel", "dank", "wil", "heeft", "bent", "alvast"}
_EN_WORDS = {"the", "and", "my", "i", "you", "to", "not", "can", "it", "our", "a", "of", "for", "on", "this",
             "that", "with", "please", "have", "be", "your", "are", "how", "do", "what", "me", "thanks", "hi"}


def prepare(body: str | bytes, content_type: str = "text/plain") -> CleanInput:
    text = decode(body) if isinstance(body, bytes) else body
    if len(text.encode("utf-8")) > MAX_BYTES:
        raise InputRejected("too_large", f"> {MAX_BYTES} bytes")
    original_chars = len(text)
    hidden: list[str] = []
    signals: list[str] = []
    if content_type == "text/html" or re.match(r"\s*<(?:!doctype|html|div|p)\b", text, re.I):
        text, hidden, signals = html_to_text(text)
    stripped = strip_quoted(text)
    if stripped != text.strip():
        signals.append("quoted_history_removed")
    text = stripped
    if len(text) < MIN_CHARS:
        raise InputRejected("empty", "nothing left after cleaning")
    if len(text) > MAX_CLEAN_CHARS:
        text = text[:MAX_CLEAN_CHARS]
        signals.append("truncated")
    return CleanInput(text=text, language=detect_language(text), original_chars=original_chars,
                      hidden_texts=hidden, signals=signals)
