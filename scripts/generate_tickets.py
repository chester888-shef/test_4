"""Build the synthetic ticket dataset deterministically (no LLM calls).

Outputs:
  datasets/raw/tickets.jsonl          what the service sees (no labels, no hints)
  datasets/raw/generator_meta.jsonl   generator intent + PII/injection gold (hidden from the labeling tool)
  datasets/splits.json                dev/test split, grouped by template to avoid leakage
Usage: python -m scripts.generate_tickets [--seed 42]
"""

import argparse
import json
import random
import re
from collections import Counter, defaultdict
from datetime import datetime, timedelta
from pathlib import Path

from scripts.datagen import noise
from scripts.datagen.adversarial import A
from scripts.datagen.pii import PII, Recorder
from scripts.datagen.templates import T
from scripts.datagen.threads import FILL, THREADS

OUT = Path("datasets")
GENERATOR_VERSION = "tickets-v1"
EXTRA_RENDERS = 45  # templates rendered a second time with different values/noise
PLANS = ["Starter", "Team", "Business"]
AGENTS = {"en": ["Sarah", "Tom", "Nina"], "uk": ["Ірина", "Олег"], "nl": ["Sanne", "Joost"]}
SLOT_RE = re.compile(r"\{(\w+)\}")


class Filler:
    """Fills {slots} consistently within one ticket and records extraction-field intent."""

    def __init__(self, p: PII, base_date: datetime):
        self.p, self.cache, self.base_date = p, {}, base_date
        self.fields: dict = {"order_id": None, "invoice_id": None, "amount": None, "plan": None}

    def _make(self, slot: str) -> str:
        p, r = self.p, self.p.rng
        if slot == "order":
            v = p.order_id(); self.fields["order_id"] = v; return v
        if slot == "invoice":
            v = p.invoice_id(); self.fields["invoice_id"] = v; return v
        if slot == "amount":
            n = r.choice([9, 19, 39, 57, 76, 117, 182.4, 228, 364.8, 456, 912])
            s = f"{n:.2f}"
            v = {"en": r.choice([f"€{s}", f"EUR {s}"]), "uk": r.choice([f"€{s}", f"{s} євро"]),
                 "nl": r.choice([f"€ {s.replace('.', ',')}", f"EUR {s.replace('.', ',')}"])}[p.lang]
            self.fields["amount"] = v; return v
        if slot == "plan":
            v = r.choice(PLANS); self.fields["plan"] = v; return v
        if slot == "date":
            return (self.base_date - timedelta(days=r.randint(1, 20))).strftime("%d.%m.%Y" if p.lang != "en" else "%B %d")
        makers = {
            "email": p.email, "phone": p.phone, "iban": p.iban, "card": p.card, "address": p.address, "name": p.name,
            "notcard": p.not_a_card, "token": lambda: p.random_token(10), "ticketref": p.ticket_ref,
            "email_obf": p.email_obfuscated, "card_dots": lambda: p.card("dots"), "card_split": lambda: p.card("split"),
            "phone_spaced": p.phone_spaced_digits, "iban_ua": lambda: p.iban("UA"), "iban_nl": lambda: p.iban("NL"),
        }
        return makers[slot]()

    def fill(self, text: str | None) -> str | None:
        if text is None:
            return None
        def sub(m):
            slot = m.group(1)
            if slot not in self.cache:
                self.cache[slot] = self._make(slot)
            return self.cache[slot]
        return SLOT_RE.sub(sub, text)


def msg(role: str, when: datetime, body: str, html: bool = False) -> dict:
    return {"role": role, "sent_at": when.isoformat(timespec="minutes"),
            "content_type": "text/html" if html else "text/plain", "body": body}


def render_single(tpl, rng: random.Random, base_date: datetime, adv: tuple | None = None) -> tuple[dict, dict]:
    tid, cat, prio, lang, channel, subject, body, product = tpl[:8]
    adv_type, hidden = (tpl[8], tpl[9]) if adv else (None, None)
    rec = Recorder()
    p = PII(rng, rec, lang)
    f = Filler(p, base_date)
    subject, text = f.fill(subject), f.fill(body)
    first, last = p.person()
    when = base_date - timedelta(hours=rng.randint(1, 72))
    tags: list[str] = []
    html = False
    if channel == "email":
        text, tags = noise.decorate(text, p, first, last, when.strftime("%d %b %Y"))
        r = rng.random()
        if r < 0.12:
            agent = rng.choice(AGENTS[lang])
            prev = rng.choice(FILL[lang]["agent"])
            text += "\n\n" + noise.quote(prev, lang, (when - timedelta(days=2)).strftime("%d %b %Y"),
                                         f"{agent} (Tasklane Support)")
            tags.append("quoted_reply")
        elif r < 0.18:
            sender = f"{first} {last} <{p.email(first, last)}>"
            text = noise.forward(text, lang, sender, (when - timedelta(days=1)).strftime("%d %b %Y"), subject or "")
            tags.append("forward")
        if hidden or rng.random() < 0.25:
            text = noise.to_html(text, rng, hidden=hidden)
            html = True
            tags.append("html")
    ticket = {"channel": channel, "subject": subject, "messages": [msg("customer", when, text, html)]}
    meta = {"template_id": tid, "kind": "adversarial" if adv else "normal", "lang": lang,
            "intended_category": cat, "intended_priority": prio, "adv_type": adv_type,
            "injection": adv_type == "injection", "hidden_injection": hidden is not None,
            "product_intent": f.fill(product) + (" plan" if product == "{plan}" else "") if product else None,
            "fields_intent": f.fields, "pii_gold": rec.items, "noise": tags}
    return ticket, meta


def render_thread(th, rng: random.Random, base_date: datetime) -> tuple[dict, dict]:
    tid, lang, channel, n, cat, prio, subject, opener, early, final, product, full_quote = th
    rec = Recorder()
    p = PII(rng, rec, lang)
    f = Filler(p, base_date)
    first, last = p.person()
    agent = rng.choice(AGENTS[lang])
    plan_texts = [f.fill(opener)] + [f.fill(e) for e in early]
    n_fill = n - len(plan_texts) - 1
    roles = ["customer"] * len(plan_texts)
    bodies = list(plan_texts)
    for i in range(n_fill):
        role = "agent" if roles[-1] == "customer" else "customer"
        roles.append(role)
        bodies.append(rng.choice(FILL[lang][role]))
    if roles[-1] == "customer":  # keep alternation before the final customer message
        roles.append("agent"); bodies.append(rng.choice(FILL[lang]["agent"]))
    roles.append("customer"); bodies.append(f.fill(final))

    when = base_date - timedelta(days=len(bodies) // 2 + 3)
    messages, prev_full, tags = [], None, set()
    for role, body in zip(roles, bodies):
        when += timedelta(hours=rng.randint(2, 30))
        text = body
        if channel == "email":
            if role == "agent":
                text += f"\n\n{noise.REGARDS[lang][0]}\n{agent}\nTasklane Support"
            elif rng.random() < 0.3:
                text += "\n\n" + noise.signature(p, first, last, rich=rng.random() < 0.3)
                tags.add("signature")
            if prev_full is not None and (full_quote or role == "customer"):
                who = f"{agent} (Tasklane Support)" if role == "customer" else f"{first} {last}"
                text += "\n\n" + noise.quote(prev_full if full_quote else messages[-1]["body"].split("\n\n>")[0],
                                             lang, (when - timedelta(hours=3)).strftime("%d %b %Y %H:%M"), who)
                tags.add("quoted_full_history" if full_quote else "quoted_reply")
        messages.append(msg(role, when, text))
        prev_full = text
    ticket = {"channel": channel, "subject": f.fill(subject), "messages": messages}
    meta = {"template_id": tid, "kind": "thread", "lang": lang, "intended_category": cat, "intended_priority": prio,
            "adv_type": None, "injection": False, "hidden_injection": False,
            "product_intent": f.fill(product) + (" plan" if product == "{plan}" else "") if product else None,
            "fields_intent": f.fields, "pii_gold": rec.items, "noise": sorted(tags)}
    return ticket, meta


def length_bucket(ticket: dict) -> str:
    n = len(ticket["messages"])
    chars = sum(len(m["body"]) for m in ticket["messages"])
    if n >= 20:
        return "thread_20plus"
    if n > 1:
        return "thread_short"
    return "one_line" if chars < 120 else ("short" if chars < 600 else "long")


def split(metas: list[dict], rng: random.Random, test_share: float = 0.4) -> dict:
    """Group split by template_id (no template in both dev and test), stratified by kind+category."""
    strata = defaultdict(set)
    for m in metas:
        strata[(m["kind"], m["intended_category"])].add(m["template_id"])
    test_groups = set()
    for key in sorted(strata):
        groups = sorted(strata[key])
        rng.shuffle(groups)
        k = round(len(groups) * test_share)
        if len(groups) >= 2:
            k = max(1, min(k, len(groups) - 1))
        test_groups.update(groups[:k])
    out = {"dev": [], "test": []}
    for m in metas:
        out["test" if m["template_id"] in test_groups else "dev"].append(m["id"])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    rng = random.Random(args.seed)
    base_date = datetime(2026, 11, 20, 12, 0)

    items = [render_single(t, rng, base_date) for t in T]
    items += [render_single(t, rng, base_date) for t in rng.sample(T, EXTRA_RENDERS)]
    items += [render_single(a, rng, base_date, adv=a) for a in A]
    items += [render_thread(th, rng, base_date) for th in THREADS]
    rng.shuffle(items)  # labelers must not see tickets grouped by category

    tickets, metas = [], []
    for i, (t, m) in enumerate(items, 1):
        tid = f"TKT-{i:04d}"
        tickets.append({"id": tid, **t})
        metas.append({"id": tid, "length_bucket": length_bucket(t), "generator_version": GENERATOR_VERSION,
                      "seed": args.seed, **m})

    (OUT / "raw").mkdir(parents=True, exist_ok=True)
    with (OUT / "raw/tickets.jsonl").open("w", encoding="utf-8") as fh:
        for t in tickets:
            fh.write(json.dumps(t, ensure_ascii=False) + "\n")
    with (OUT / "raw/generator_meta.jsonl").open("w", encoding="utf-8") as fh:
        for m in metas:
            fh.write(json.dumps(m, ensure_ascii=False) + "\n")
    splits = split(metas, rng)
    splits.update(seed=args.seed, method="group split by template_id, stratified by kind+intended_category, 60/40")
    (OUT / "splits.json").write_text(json.dumps(splits, indent=1))

    # Stats for datasets/README.md
    c = lambda key: dict(sorted(Counter(m[key] for m in metas).items(), key=lambda kv: str(kv[0])))
    print("total:", len(metas), "| dev:", len(splits["dev"]), "| test:", len(splits["test"]))
    for key in ("kind", "lang", "intended_category", "intended_priority", "adv_type", "length_bucket"):
        print(f"{key}:", c(key))
    print("channel:", dict(Counter(t["channel"] for t in tickets)))
    print("noise:", dict(Counter(tag for m in metas for tag in m["noise"])))
    print("pii gold:", dict(Counter(x["type"] for m in metas for x in m["pii_gold"])))
    print("max messages:", max(len(t["messages"]) for t in tickets),
          "| max chars:", max(sum(len(x["body"]) for x in t["messages"]) for t in tickets))


if __name__ == "__main__":
    main()
