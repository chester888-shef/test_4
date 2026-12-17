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
docker compose exec app python -m scripts.cost_table        # вартість і TCO з виміряних токенів
docker compose exec app python -m scripts.load_test         # навантаження на фальшивій моделі, ~6 хв
docker compose exec -T db psql -U triage -d triage < sql/report.sql   # виклики, помилки, вартість
```

## Яка модель що робить

Без налаштувань працює `DEFAULT_PROVIDER`, друга безкоштовна модель — резерв. Окремо для класифікації й чернеток, перша в списку працює, решта — резерв:

```bash
TRIAGE_ROUTE=gemini:gemini-3.1-flash-lite,groq:openai/gpt-oss-20b
DRAFT_ROUTE=gemini:gemini-3.5-flash-lite,groq:qwen/qwen3.8-27b
```

## Стан

Готово. Чого не виміряно: [звіт, розділ 7](docs/REPORT.md). Чекліст: [TASKS.md](TASKS.md).
