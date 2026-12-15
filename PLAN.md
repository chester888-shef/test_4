# PLAN — Triage Assistant (4 робочі дні)

Джерело вимог: `тестове-4.md`. Чекліст: `TASKS.md`. Поточний стан: `STATUS.md`.

## Критичний шлях

```
Ключі + проба квот ─┐
Таксономія ─────────┼─> База політик ─> Сирі звернення ─> Інструмент розмітки ─> Ручна розмітка (≥100 + 30 еталонів)
                    │                                                              │
                    │        Triage (structured output) ─> Eval harness ─> Чернетки ─> Ручні оцінки 30 ─> Калібрування judge
                    │                                                              │
                    └──────────────────────────────> Context-стратегії ─> Прогони на test ─> REPORT / TCO
Незалежні від даних (паралельно): Bedrock-адаптер, Stubber/fake, тести збоїв, circuit breaker, self-hosted docs
```

Вузьке місце: ручний час користувача (розмітка ~4–6 год, оцінки judge ~1.5 год) і денні ліміти токенів безкоштовних API.

## День 1 — фундамент і дані
- Скелет: FastAPI + PostgreSQL + Docker Compose, конфіг через env, `.env.example`.
- Абстракція провайдера + адаптери (2 безкоштовні провайдери).
- Скрипт проби квот, фіксація лімітів з датою.
- Таблиця логування LLM-викликів у Postgres; кеш відповідей на диску.
- Таксономія (рішення користувача).
- Синтетична база політик (~80 сторінок), ≥170 сирих звернень (≥25 adversarial), gold PII/injection від генератора.
- Інструмент ручної розмітки. Користувач розмічає dev-частину (≥50).
- Валідація входу (мова, розмір, кодування, HTML, цитати), PII regex + Luhn.

## День 2 — guardrails, triage, eval
- PII: ≥2 підходи, precision/recall/latency. Reversible redaction.
- Injection: ≥2 підходи, виміри на adversarial і чистих листах (FPR).
- Structured output: tool use / JSON schema + Pydantic + retry (N) + fallback.
- Eval harness однією командою: accuracy, macro-F1, confusion matrix, exact match, field F1, Markdown/HTML-звіт, regression gate (−3 пп).
- Паралельно: Bedrock Converse/ConverseStream, Stubber, fake, 4 сценарії збоїв, retry з jitter, circuit breaker, fallback, IAM JSON.
- Користувач: дорозмітка до 100 + 30 еталонних відповідей.

## День 3 — чернетки й контекст
- `POST /draft` зі streaming, output guardrails, grounding check.
- Чернетки на dev → ручні оцінки 30 → judge, kappa, ітерації рубрики, position/verbosity bias.
- Token counting (звірка з usage, «символи/4»), token budget (зокрема 8k), 3 стратегії довгих тредів.
- Запуск довгих прогонів.

## День 4 — експерименти й звіт
- Prompt caching (≥20 запитів, стабільний/зламаний префікс), Bedrock `cachePoint` + розрахунок.
- Lost-in-the-middle.
- ≥4 конфігурації на test.
- Роутинг, load test проти fake (latency, 429, backpressure).
- `docs/SELF_HOSTED.md`, скрипт TCO, `docs/REPORT.md`, бізнес-рекомендація.
- Фінальний аудит за `TASKS.md`.

## Що скорочуємо, якщо відстаємо
1. Власний eval harness замість promptfoo/DeepEval.
2. SQL-звіт замість дашборду.
3. Мінімальні розміри вибірок, що ще відповідають вимогам (test ≈ 50–60).
Обов'язкові вимоги не пропускаємо — лише спрощуємо реалізацію.
