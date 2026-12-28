# Triage Assistant

Сервіс для команди підтримки SaaS-продукту: класифікує звернення, витягує дані й пише чернетку відповіді за політиками компанії. Мови: англійська, українська, нідерландська. Усі дані синтетичні.

## Запуск

```bash
cp .env.example .env      # впишіть GEMINI_API_KEY і/або GROQ_API_KEY, обидва безкоштовні
docker compose up --build
```

Сервіс: http://localhost:8000, інтерактивна документація: http://localhost:8000/docs.

**Без жодного ключа** можна подивитися, як працює конвеєр: `DEFAULT_PROVIDER=bedrock-fake` у `.env`. Відповідає емулятор, тож зміст відповідей умовний.

## API

| Запит | Що повертає |
|---|---|
| `POST /triage` | категорія, пріоритет, тон, мова, поля, вердикт щодо атаки і що робити далі |
| `POST /draft` | чернетка потоком (server-sent events); кожне речення перевірене до показу |
| `GET /health` | стан сервісу і бази |

```bash
curl -N -X POST localhost:8000/draft -H 'content-type: application/json' \
  -d '{"subject":"Refund","messages":[{"role":"customer","body":"Please refund TL-123456, I bought the annual plan yesterday."}]}'
```

## Як це влаштовано

```
лист → розмір, HTML, цитати, мова → вмістити в бюджет токенів → приховати персональні дані → пошук атаки
     → класифікація (JSON-схема, повтор із помилкою, резервний провайдер)
     → чернетка по реченнях → перевірки: числа з політики, вигадані дії, чужі дані, мова
     → повернути персональні дані → людина
```

| Папка | Вміст |
|---|---|
| `app/` | сервіс: провайдери, захист, класифікація, чернетки |
| `evals/` | метрики, звіт, regression gate, LLM-суддя |
| `datasets/` | звернення, розмітка, політики, [опис](datasets/README.md) |
| `scripts/` | генерація даних, досліди |
| `runs/` | сирі результати кожного досліду |
| `docs/` | **[звіт і рекомендація](docs/REPORT.md)**, [власний сервер](docs/SELF_HOSTED.md), [Bedrock](docs/BEDROCK.md) |
| `pricing/`, `sql/`, `infra/` | ціни з джерелами, звіт по викликах, IAM-політика і конфіг vLLM |

Чому зроблено саме так, зокрема невдачі й обмеження: [DECISIONS.md](DECISIONS.md). Хто що робив, людина чи ШІ: [AI_LOG.md](AI_LOG.md).

## Перевірка

```bash
docker compose exec app python -m pytest -q            # тести, без мережі до AI
docker compose exec app python -m evals.run --offline  # метрики й regression gate на збережених відповідях, без ключів
docker compose exec app python -m evals.run            # те саме, але з викликом моделі, де відповіді ще немає
docker compose exec app python -m evals.compare --offline   # таблиці звіту: 5 конфігурацій на test, без ключів
docker compose exec app python -m evals.calibrate --split dev   # калібрування судді на ручних оцінках (потрібен GROQ_API_KEY)
docker compose exec app python -m evals.calibrate --split test  # фінальна перевірка судді на test
docker compose exec app python -m evals.bias                # bias судді: довжина й порядок (потрібен GROQ_API_KEY)
docker compose exec app python scripts/review_agreement.py  # 20 міток кандидата проти golden, без ключів
docker compose exec app python -m scripts.cost_table        # вартість і TCO з виміряних токенів
docker compose exec app python -m scripts.load_test         # навантаження на фальшивій моделі, ~6 хв
docker compose exec -T db psql -U triage -d triage < sql/report.sql   # виклики, помилки, вартість
```

### Калібрування judge

30 чернеток лежать у `datasets/drafts/calibration.jsonl` (16 dev, 14 test; 19 від сервісу, 11 навмисно без політик),
ручні оцінки людини — у `datasets/labels/draft_scores.jsonl` (перша версія незмінно в `draft_scores_v1.jsonl`).
Перебудувати чернетки: `python -m scripts.make_calibration_drafts` (~60 викликів моделі, кешуються).
Сторінка ручної оцінки сліпа (не показує модель, конфіг, split чи інші оцінки):
`docker compose exec app uvicorn scripts.scorer:app --host 0.0.0.0 --port 8001` → http://localhost:8001.

Judge — `evals/judge.py` (judge-v3, Groq `gpt-oss-120b`), інша модель, ніж автор чернеток; ті самі 4 критерії й
шкала, що в людини: `policy` 0–2, `complete` 0–2, `promises` 0–1, `tone` 0–2. Згоду рахує `evals/agreement.py`:
quadratic weighted kappa, Cohen's kappa і 95% bootstrap-інтервал. `evals.calibrate` друкує таблицю agreement,
kappa, weighted kappa, 95% CI та середні оцінки й пише `runs/judge_<версія>_<split>_<ts>.json`.

Рубрику міняли лише на dev (v1 → v2 → v3), test запускали один раз з фінальною v3. Результат D-025: середня
weighted kappa на dev — 0.397 / 0.403 / 0.449, на test — **0.067**. Тому judge не відкалібрований: його оцінки
використовуються лише для порівняння конфігурацій у середньому, не для рішення про окрему чернетку.
Збережені прогони: `runs/judge_judge-v{1,2,3}_dev_*.json`, `runs/judge_judge-v3_test_1797344592.json`;
bias: `runs/judge_bias_1797426129.json`. У поточному коді є лише v3, тому v1 і v2 відтворюються зі збережених
прогонів; kappa з них можна перерахувати функціями `cohen_kappa`, `weighted_kappa`, `interval` з `evals/agreement.py`.

## Яка модель що робить

Без налаштувань працює `DEFAULT_PROVIDER`, друга безкоштовна модель — резерв. Окремо для класифікації й чернеток, перша в списку працює, решта — резерв:

```bash
TRIAGE_ROUTE=gemini:gemini-3.1-flash-lite,groq:openai/gpt-oss-20b
DRAFT_ROUTE=gemini:gemini-3.5-flash-lite,groq:qwen/qwen3.8-27b
```

## Стан

Готово. Чого не виміряно: [звіт, розділ 7](docs/REPORT.md). Чекліст: [TASKS.md](TASKS.md).
