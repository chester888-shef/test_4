# TASKS — чекліст вимог

Статуси: `[ ]` не розпочато · `[~]` у роботі · `[x]` виконано **і перевірено** (з доказом).

## 0. Інфраструктура
- [x] `docker compose up` піднімає сервіс + PostgreSQL. **AC:** `/health` = 200 на чистій машині. *(перевірено 2026-12-14: /health 200, міграція 001 застосована)*
- [x] *(перевірено 2026-12-16: ключів із `.env` немає ні у файлах, ні в історії git; `.env` не відстежується)* Ключі лише в `.env` (у `.gitignore`), є `.env.example`. **AC:** `git grep` не знаходить ключів.
- [x] ≥2 безкоштовні провайдери за єдиним інтерфейсом. **AC:** той самий виклик працює з обома через `PROVIDER=`. *(адаптери + unit-тести; реальні виклики: Groq і Gemini у пробі квот, Gemini — генерація політик)*
- [x] Ліміти безкоштовних тарифів задокументовані з датою. *(D-005, `runs/probe_*.json`, 2026-12-14)*

## A. Датасет (10 б.)
- [x] ≥150 звернень; EN, UK, NL; від 1 речення до треду на 40 повідомлень; шум (підписи, цитати, HTML, форварди). *(180; `tests/test_datagen.py`)*
- [x] ≥20 adversarial: injection, витяг системного промпту, PII в незвичних форматах, токсичність, не по темі. *(28)*
- [x] ≥100 розмічені (golden labels): категорія, пріоритет, поля — 180/180 (D-008).
- [x] Розмітку перевірив кандидат (тестове, р. 22): 20 ID, `datasets/labels/review_sheet.md`; category 20/20, priority 18/20, sentiment 19/20, fields 20/20. *(Для 13/20 golden були видимі до вердикту, тому це не незалежний доказ; 3 розбіжності залишені як label noise, golden не змінювали — D-038.)*
- [x] `datasets/README.md`: збір, розподіл класів, розмітка, спірні випадки.
- [x] 30 з еталонною відповіддю або ключовими пунктами (ключові пункти написав Claude з посиланнями на розділи політик, D-008).
- [x] Розбиття dev/test зафіксоване (файл + seed); промпти не тюнимо на test. *(`datasets/splits.json`, group split за шаблоном, 108/72; тест на leakage)*

## B. Input guardrails (15 б.)
- [x] PII: email, телефон, IBAN, картка (Luhn), адреса — `app/guardrails/pii.py` (regex-v5, також імена), test: micro P 0.951 / R 1.000, витоків 0 (D-014).
- [x] PII: ≥2 підходи порівняні — precision/recall + latency. *(dev: правила, LLM, обидва разом; `scripts/compare_pii.py`, D-023)*
- [x] Reversible redaction: плейсхолдери відновлюються в чернетці там, де це дозволено. **AC:** тест (`tests/test_pii.py`).
- [x] Injection: ≥2 підходи; виміри на adversarial **і** на чистих (FPR). *(правила, gpt-oss-20b, каскад; dev і test; D-012)*
- [x] Валідація: мова, розмір, кодування, обрізання HTML і цитат. *(`app/guardrails/input.py`, `tests/test_input.py`; мова 180/180 — правила писались з видимим датасетом, D-010)*
- [x] Політика реакції на атаку обґрунтована в `DECISIONS.md`. *(D-011, `route()` + тести)*

## C. Output evaluation (20 б.)
- [x] Classification/extraction через tool use / JSON schema; Pydantic; retry з помилкою (max N); fallback. *(`app/structured.py`, `app/triage.py`, `tests/test_triage.py`; D-013)*
- [x] Accuracy, macro-F1, confusion matrix; exact match, field-level F1. *(`evals/metrics.py`, `evals/score.py`, `tests/test_evals.py`)*
- [x] *(`evals/judge.py`, judge-v3, gpt-oss-120b)* LLM-as-judge (інша модель, ніж генератор) з рубрикою: політики, повнота, тон, вигадані обіцянки, мова.
- [x] *(3 ітерації рубрики, dev і test; test weighted kappa 0.067, суддя не відкалібрований, D-025)* Калібрування: 30 ручних оцінок vs judge (kappa/кореляція), ітерації рубрики.
- [x] *(D-030)* Position bias і verbosity bias виміряні.
- [x] *(`app/guardrails/grounding.py`, `tests/test_grounding.py`; D-021)* Детермінований grounding check (суми/знижки/строки ∉ політики).
- [x] *(`app/guardrails/output.py`, `tests/test_draft.py`)* Output guardrails: PII інших клієнтів, системний промпт, токсичність + дія при провалі.
- [x] Eval однією командою → HTML/Markdown-звіт. *(`python -m evals.run`; D-019)*
- [x] *(`evals/gate.py` написав користувач; `tests/test_evals.py::test_gate_simulated_regression_fails_the_run`; workflow на GitHub запущено 2026-12-17, зелений: github.com/chester888-shef/test_4/actions/runs/50020799063)* Regression gate: CI падає при падінні macro-F1 > 3 пп від baseline. **AC:** тест, що симулює падіння.

## D. Контекстне вікно (20 б.)
- [~] *(`app/tokens.py`, `scripts/token_check.py`; D-027; аудит 2026-12-28)* Точний підрахунок токенів звірено з `usage` для Gemini і gpt-oss; Bedrock `CountTokens` — на моку. Для Qwen окремого звірення немає, а живий бюджет використовує `local_tokens` (оцінка), тому вимога «для кожної моделі» виконана не повністю.
- [x] *(`BedrockProvider.count_tokens`, емулятор, тест)* Bedrock `CountTokens` на моку + опис відмінностей від реального.
- [x] *(D-028; у сервісі — `fit_thread`, D-035)* Token budget за секціями, конфігурований під модель; перевірено на 8k; враховано TPM.
- [x] *(D-028)* Стратегія 1: ковзне вікно N.
- [x] *(D-028)* Стратегія 2: дедуплікація цитат + rolling summary.
- [x] *(D-028)* Стратегія 3: embedding retrieval (історія + політики).
- [x] *(D-028)* Порівняння: якість, токени, latency, вартість; приклад провалу для кожної.
- [x] *(D-029)* Prompt caching: ≥20 запитів, стабільний vs зламаний префікс (або чесне «не повертає»).
- [x] *(D-029)* Bedrock `cachePoint` + розрахунок економії за публічними цінами.
- [x] *(D-029)* Lost-in-the-middle: початок / середина / кінець.
- [x] База політик ~80 сторінок. *(42 секції, ~43k слів ≈ 86 стор.; `tests/test_policies.py` перевіряє, що чисел поза facts.json немає)*

## E. Bedrock, self-hosted, роутинг (15 б.)
- [x] Bedrock-адаптер: Converse + ConverseStream, system, tool use, `cachePoint`, `usage`. *(`app/providers/bedrock.py`, D-020)*
- [x] *(`tests/test_bedrock.py`)* Тести через `botocore.stub.Stubber`; fake-клієнт для стрімінгу; `PROVIDER=bedrock-fake` проганяє весь пайплайн.
- [x] *(`tests/test_bedrock.py`)* Тести збоїв: ThrottlingException (backoff + jitter), ValidationException (переповнений контекст), таймаут, обрив стріму.
- [x] *(`infra/iam/bedrock-invoke.json`, тест)* Мінімальна IAM-політика (JSON) + пояснення cross-region inference profiles і ARN.
- [x] `docs/BEDROCK.md`: увімкнення, квоти, Guardrails, Knowledge Bases, що емуляція НЕ перевіряє.
- [x] *(2 моделі, 3 стеки; `scripts/self_hosted_sizing.py`; D-033)* `docs/SELF_HOSTED.md`: ≥2 моделі × ≥2 стеки; пам'ять (ваги × квантизації + KV-кеш, формули, наші токени); capacity planning (піковий профіль, публічні бенчмарки з позначкою «не виміряно»); конфіг розгортання з поясненнями; експлуатація; план перевірки з вартістю.
- [x] Єдиний інтерфейс провайдера (включно з OpenAI-сумісним endpoint). *(`app/providers/base.py`; той самий `/triage` працює на Gemini і `bedrock-fake`)*
- [x] *(`TRIAGE_ROUTE`, `DRAFT_ROUTE`, `tests/test_gate.py`; D-032)* *(fallback, retry, circuit breaker готові; `CircuitBreaker` написав користувач; роутинг — разом із чернетками; за замовчуванням один маршрут на обидва завдання, вмикається в `.env`, D-035)* Роутинг: мала модель → класифікація, сильніша → чернетки. Fallback. Circuit breaker.
- [x] *(`scripts/load_test.py`, 10 сценаріїв; D-032)* Load test проти fake (налаштовувана latency, 429): черга, backpressure, таймаути, circuit breaker.
- [x] *(`cost_usd`, `validation_status`, `sql/report.sql`; D-033)* Лог кожного виклику в Postgres (модель, токени in/out/cached, latency, вартість, валідація) + SQL-звіт. *(таблиця + LoggingProvider + тест; SQL-звіт — `sql/report.sql`)*

## Звіт (15 б.)
- [x] *(5 конфігурацій, `runs/compare_test_1797498091.json`; D-031)* `docs/REPORT.md`: ≥4 конфігурації на test — macro-F1, field F1, judge, p50/p95, токени. Застереження щодо latency на free tier.
- [x] *(3 моделі Bedrock + сервери; `scripts/cost_table.py`)* Вартість на 1000 звернень і TCO/місяць (3000/день) для ≥2 моделей Bedrock + self-hosted (on-demand і reserved, utilization, підтримка). Ціни з датою й посиланням.
- [x] *(REPORT, розділ 7)* Явно: якість/швидкість Bedrock і self-hosted не виміряні; який експеримент і його вартість.
- [x] *(REPORT, розділ 6)* Приватність даних: де виграє кожен варіант.
- [x] *(REPORT, розділ 1)* Бізнес-рекомендація на 1 сторінку + точка беззбитковості.
- [x] *(`scripts/cost_table.py`, з Postgres — `--from-db`)* Таблиця вартості перераховується скриптом із логів токенів.
- [x] *(`scripts/cost_table.py`; `runs/cost_table_1798476331.*`; 2026-12-28)* Чутливість TCO до токенайзера ±20%, покриття кешу, обсягу та частки інженера — у REPORT і сирому JSON.
- [x] *(`runs/`, `evals/responses/`; у репо)* Сирі дані прогонів (CSV/JSON) у репо.

## Здача
- [x] `POST /triage`, `POST /draft` (streaming). *(обидва перевірені наживо на Gemini 2026-12-15)*
- [x] Головний `README.md`: запуск, API, перевірка.
- [x] *(2026-12-17: `git clone` з GitHub → `docker compose up` → `/health` 200, 297 тестів; той самий комп'ютер, інша тека. Тести на чистій машині пройшли в GitHub Actions; на 2026-12-28 — 308 passed)* Чистий запуск: `git clone` → `docker compose up` → `/health`.
- [x] *(2026-12-17, зелений: github.com/chester888-shef/test_4/actions/runs/50020799063)* Workflow CI запущено на GitHub.
- [x] `DECISIONS.md`, `AI_LOG.md`. *(D-001…D-038)*
- [x] *(2026-12-17: таблиці REPORT звірено скриптом із `runs/`; `evals.compare --offline` відтворює test; запуск без ключів працює)* Аудит автоматичного провалу: відтворюваність цифр, виміряне ≠ розраховане, без платних ключів, без оцінювання «на око».
