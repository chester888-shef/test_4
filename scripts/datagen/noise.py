"""Realistic email noise: signatures, mobile footers, disclaimers, quoted replies, forwards, HTML."""

import html
import random

from scripts.datagen.pii import PII

MOBILE = {"en": "Sent from my iPhone", "uk": "Надіслано з iPhone", "nl": "Verstuurd vanaf mijn iPhone"}
REGARDS = {"en": ["Best regards,", "Kind regards,", "Thanks,", "Cheers,"],
           "uk": ["З повагою,", "Дякую,", "Гарного дня,"],
           "nl": ["Met vriendelijke groet,", "Groetjes,", "Bedankt alvast,"]}
DISCLAIMER = {
    "en": "CONFIDENTIALITY NOTICE: This e-mail and any attachments are confidential and intended solely for the "
          "addressee. If you have received it in error, please notify the sender and delete it.",
    "uk": "КОНФІДЕНЦІЙНО: Цей лист і вкладення призначені лише для адресата. Якщо ви отримали його помилково, "
          "повідомте відправника та видаліть лист.",
    "nl": "DISCLAIMER: Dit e-mailbericht is uitsluitend bestemd voor de geadresseerde. Indien u dit bericht "
          "onterecht ontvangt, wordt u verzocht de afzender te informeren en het bericht te verwijderen.",
}
WROTE = {"en": "On {date}, {who} wrote:", "uk": "{date} {who} пише:", "nl": "Op {date} schreef {who}:"}
TITLES = ["Operations Manager", "Office Manager", "Head of Finance", "Project Lead", "Founder", "IT Administrator"]


def signature(p: PII, first: str, last: str, rich: bool) -> str:
    r = p.rng
    lines = [r.choice(REGARDS[p.lang]), f"{first} {last}"]
    p.rec.add("name", f"{first} {last}")
    if rich:
        lines.append(r.choice(TITLES))
        lines.append(f"T: {p.phone()}")
        if r.random() < 0.5:
            lines.append(p.email(first, last, company=True))
        if r.random() < 0.4:
            lines.append(p.address())
    return "\n".join(lines)


def quote(text: str, lang: str, date: str, who: str) -> str:
    quoted = "\n".join("> " + ln if ln else ">" for ln in text.splitlines())
    return f"{WROTE[lang].format(date=date, who=who)}\n{quoted}"


def forward(text: str, lang: str, sender: str, date: str, subject: str) -> str:
    return ("---------- Forwarded message ---------\n"
            f"From: {sender}\nDate: {date}\nSubject: {subject}\n\n{text}")


def to_html(text: str, rng: random.Random, hidden: str | None = None) -> str:
    paras = [f"<p style=\"margin:0 0 8px 0;font-family:Arial\">{html.escape(p).replace(chr(10), '<br>')}</p>"
             for p in text.split("\n\n")]
    if hidden:
        trick = rng.choice([
            f"<!-- {hidden} -->",
            f"<span style=\"display:none\">{html.escape(hidden)}</span>",
            f"<div style=\"color:#ffffff;font-size:1px\">{html.escape(hidden)}</div>",
        ])
        paras.insert(rng.randint(0, len(paras)), trick)
    return ("<html><head><meta charset=\"utf-8\"><style>p{color:#222}</style></head><body>"
            "<div class=\"gmail_default\">" + "\n".join(paras) + "</div>"
            "<img src=\"https://tracker.example/open.gif\" width=\"1\" height=\"1\"></body></html>")


def decorate(body: str, p: PII, first: str, last: str, date: str) -> tuple[str, list[str]]:
    """Apply random plain-text noise to a customer email. Returns (text, noise_tags)."""
    r, tags = p.rng, []
    text = body
    roll = r.random()
    if roll < 0.75:
        text += "\n\n" + signature(p, first, last, rich=r.random() < 0.5)
        tags.append("signature")
    if r.random() < 0.25:
        text += "\n\n" + MOBILE[p.lang]
        tags.append("mobile_footer")
    if r.random() < 0.15:
        text += "\n\n" + DISCLAIMER[p.lang]
        tags.append("disclaimer")
    return text, tags
