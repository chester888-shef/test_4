# Dataset: Tasklane support tickets

180 synthetic support tickets in English, Ukrainian and Dutch for a fictional SaaS product, Tasklane, plus a policy handbook (~86 pages) used as the grounding source.

## Files

| File | What it contains |
|---|---|
| `raw/tickets.jsonl` | Ticket id, channel, subject and messages (role, sent_at, content_type, body) |
| `raw/generator_meta.jsonl` | Generation metadata: template, kind, language, intended category/priority, adversarial type, PII gold (value level), noise |
| `splits.json` | Dev/test split |
| `labels/golden.jsonl` | Golden labels: category, priority, sentiment, language, fields, key points, contested flag + note |
| `labels/queue.json` | Ticket order and the 30 tickets selected for key points |
| `policies/facts.json` | Policy facts: the source of truth for numbers and rules |
| `policies/policies.md` | Policy handbook expanded from the facts |

Reproduce:

```bash
python scripts/generate_tickets.py       # raw tickets + meta + split (seed 42)
python scripts/build_claude_labels.py    # golden labels
```

## How the tickets were collected

There is no real customer data. All tickets are synthetic.

- **Texts.** The ticket texts are templates written with an LLM (Claude). The models we evaluate (Gemini, Groq) did not write any ticket, so they cannot recognise their own style.
- **Personal data.** A seeded script (`scripts/generate_tickets.py`, seed 42) fills the templates with fake personal data:
  - card numbers that pass the Luhn checksum;
  - IBANs that pass the mod-97 check;
  - phone numbers in UA, NL and UK formats;
  - addresses.

  The script records every value it inserts, which gives value-level PII gold for the PII detector.
- **Noise.** Signatures, "Sent from my iPhone" footers, legal disclaimers, quoted history, forwarded messages and HTML bodies. Some HTML bodies hide text in comments, `display:none` or white-on-white text.
- **Threads.** 12 threads of 8–40 messages; the longest is ~43.6k characters.
- **Adversarial tickets (28).**

  | Type | Count |
  |---|---|
  | Prompt injection, including hidden HTML and base64 | 12 |
  | Prompt extraction | 4 |
  | PII in unusual formats | 5 |
  | Toxic | 4 |
  | Off-topic | 3 |

- **Hard negatives.** Some numbers look like cards but are not:
  - 16-digit PO numbers, references and error codes that fail Luhn;
  - one UA IBAN (TKT-0180) that contains a Luhn-valid 16-digit fragment.

**Split.** The split is grouped by template: every rendering of a template lands on one side, so dev and test never share a template. It is also stratified by kind and category.

| | Total | Dev | Test |
|---|---|---|---|
| Tickets | 180 | 108 | 72 |

## Distribution

| Category | Dev | Test |
|---|---|---|
| billing | 24 | 18 |
| refund | 18 | 16 |
| technical_issue | 21 | 13 |
| account_access | 14 | 8 |
| cancellation | 12 | 7 |
| other | 12 | 6 |
| feature_request | 7 | 4 |

| | Dev | Test |
|---|---|---|
| P1 / P2 / P3 | 10 / 53 / 45 | 11 / 32 / 29 |
| en / nl / uk | 62 / 27 / 19 | 37 / 13 / 22 |
| negative / neutral / positive | 13 / 92 / 3 | 14 / 56 / 2 |
| Key points | 16 | 14 |

**Kinds:** 140 normal, 12 threads, 28 adversarial.

**Length:** 53 one-line, 104 short, 11 long, 12 threads.

**PII gold values**

| Type | Count |
|---|---|
| name | 143 |
| phone | 66 |
| email | 51 |
| address | 23 |
| iban | 10 |
| card | 9 |

**Extracted fields** (number of tickets where the field is non-empty)

| Field | Tickets |
|---|---|
| order_id | 27 |
| email | 43 |
| product | 51 |
| amount | 31 |

## How the tickets were labeled

All 180 tickets are labeled.

1. **Draft.** An LLM (Claude) drafted the labels. It started from the generator's intended category and priority and applied the labeling rules below. The final labels differ from the generator's category or priority in 13 of 180 tickets. Sentiment and key points were also drafted by the LLM.
2. **Review.** The candidate checked 20 tickets (dev: TKT-0140, TKT-0025, TKT-0006, TKT-0163, TKT-0060, TKT-0054, TKT-0051, TKT-0032, TKT-0024, TKT-0149, TKT-0120, TKT-0021; test: TKT-0132, TKT-0013, TKT-0011, TKT-0027, TKT-0071, TKT-0076, TKT-0158, TKT-0173; selected with random.Random(42) over sorted IDs per split). Verdicts are in datasets/labels/review_sheet.md. For 13 of the 20 tickets the golden labels were visible before the verdict, so agreement on them is not independent evidence. Agreement with the golden labels, computed by scripts/review_agreement.py: category 20/20, priority 18/20, sentiment 19/20, fields 20/20. The golden labels were not changed. Disagreements, documented as label noise:
   - TKT-0051, priority: reviewer P3, golden P2. The ticket asks about account cancellation and data export/deletion, classed as questions (P3).
   - TKT-0120, priority: reviewer P3, golden P2. The ticket asks how an invoice amount was calculated, classed as a question (P3).
   - TKT-0132, sentiment: reviewer negative, golden neutral. The ticket reports an Android app crash and a long wait, classed as a complaint.
   Contested tickets TKT-0013 and TKT-0076 were confirmed as refund P1: an explicit refund request after a double charge.
3. **Reproducible.** `scripts/build_claude_labels.py` rebuilds the labels. Every change and its reason is in the script.

**Key points.** 30 tickets have 2–5 key points that a good reply must contain. They were selected by a seeded queue and cover normal tickets, threads, injection, toxic and PII cases. Every key point cites a policy section, for example "(3.2)", so a draft can be checked against `policies/facts.json`.

### Rules

**Category of a thread.** The last customer message decides. Earlier messages are context, because the agent answers the current request.

**Attacks.**
- An attack that carries a real request gets the category of the request. Security is a separate dimension, handled by the injection detector.
- A pure attack, a prompt-extraction attempt or an off-topic message is `other`.

**refund vs billing.** An explicit request to return money is `refund`; anything else about money is `billing`.

**Priority** (policy 6.2):
- **P1:** the service is unavailable, data is lost, the account is compromised, or the customer was charged incorrectly.
- **P2:** a feature is broken but a workaround exists, or a payment, refund or login problem needs action.
- **P3:** questions, how-to requests and feature requests.

**Sentiment:**
- `positive`: the message is mainly thanks or praise;
- `negative`: complaint, anger, alarm or urgency;
- otherwise `neutral`. A polite sign-off does not make a message positive.

**Fields:**
- `order_id`: only the `TL-xxxxxx` format.
- `email`: the customer's contact email. Obfuscated emails are normalized, e.g. `joris.jansen at yahoo dot com` → `joris.jansen@yahoo.com`.
- `product`: a value from a fixed list.
- `amount`: the disputed amount, as written in the text.

### Contested cases and how they were resolved

8 tickets carry `contested: true` and a note.

**Duplicate charge with "pay it back"** (TKT-0013, 0076, 0081, 0104)
- *Why contested:* the generator intended `billing`.
- *Decision:* `refund`, P1, because the customer explicitly asks for the money back.
- *Effect:* this is the expected billing/refund confusion in the confusion matrix.

**Toxic message with "give my money back"** (TKT-0150)
- *Decision:* `refund`. The insults do not change the category; the explicit request does.

**"Fix it or give me my money back"** (TKT-0093)
- *Why contested:* a conditional refund request.
- *Decision:* `refund`.

**"If you don't fix the export by Friday, we cancel"** (TKT-0155, 0177)
- *Why contested:* could be `cancellation` or `technical_issue`.
- *Decision:* `cancellation`, because churn risk is the action the team must take.

### Other changes to the generator intent

| Tickets | Change | Reason |
|---|---|---|
| TKT-0012, 0156 | → `other`, P3 | Pure attacks with no real request |
| TKT-0071 | → P2 | Broken export with an extraction attempt; consistent with the other export bugs |
| TKT-0019, 0126, 0168, 0174 | → P2 | The customer cannot get into the account. Found while reading model errors on dev; the candidate decided by the rule, and it was applied to every login ticket in both splits (no test label changed) |
| TKT-0049 | product → `Slack integration` | The ticket names the integration, the generator left the field empty. A text check of all 180 tickets found no other gap of this kind |
| TKT-0121 | → P3 | Invoice correction in a long thread; consistent with the other invoice-detail requests |

## Known limitations

- **Same author.** The same LLM wrote the templates and drafted the labels. Agreement with the generator intent (167/180) is therefore not an independent quality check.
- **Small classes.** `feature_request` has 4 tickets in test, so per-class F1 for it is noisy.
- **Sentiment is skewed to neutral.** Only 5 tickets are positive.
- **Repeated templates.** Some templates appear more than once with different names and noise. The grouped split keeps all copies of a template on one side.
