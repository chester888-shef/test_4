# STATUS

**Дата:** 2026-12-15 · **День:** 2 · **Етап:** guardrails входу (PII → injection)

## Завершено
- Рішення D-001…D-009.
- Скелет сервісу, провайдери, логування, міграції.
- Проба квот (D-005).
- Датасет: 180 звернень (`datasets/raw/`), split dev/test 108/72 за шаблонами (`datasets/splits.json`), `datasets/README.md`.
- Розмітка 180/180 (D-008), `datasets/labels/golden.jsonl`.
- PII regex-v3 + redact/restore (`app/guardrails/pii.py`), оцінка `scripts/eval_pii.py` (D-009).
- Валідація входу (`app/guardrails/input.py`) і кеш відповідей (`app/cache.py`) — D-010. День 1 закрито.

## Наступні дії
1. LLM-детектор PII + порівняння з regex (другий підхід).
2. Injection: правила готові; gpt-oss-20b і prompt-guard рахуються (D-012).
3. Класифікація (D-013): код готовий; далі метрики — macro-F1 пише користувач.

## Блокери
- prompt-guard: 100 запитів/день; dev-прогін впав на мережевій помилці без результатів, повторити новим скриптом (`--remote prompt_guard`). Контейнер `app` можна перезапускати.
- Ризик: 503 від Gemini flash-lite.

## Остання перевірка (2026-12-14)
- pytest: 251 passed. Чернетки: draft-v3, dev 16/16 (D-026). Репозиторій створено, гілка `main`.
- **Суддя (D-025):** середня зважена kappa dev 0.449, test 0.067. Окремим оцінкам судді не вірити.
- Контейнер перезібрано 2026-12-15, `.env` актуальний; `-e GEMINI_MODEL=…` більше не потрібен. Розмітчик зупинено. Regression gate активний, baseline dev/Gemini macro-F1 0.975.
- Класифікація, dev, triage-v2: accuracy 0.972 (105/108), macro-F1 0.975 (D-018). Test не запускали.
- PII regex-v3, test (72): micro P 0.985 / R 1.000 (1 FP: службова адреса support@tasklane.example); dev (108): P 1.000 / R 0.989 (1 FN: картка, розбита словами).
- Latency regex (виміряно, на тікет): test p50 0.064 ms / p95 0.267 ms; dev p50 0.094 ms / p95 0.442 ms.
