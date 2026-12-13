# EdTech — Вариант C. Заявки

Ты отвечаешь за сервис **«Заявки»**. Твоя задача — реализовать метод `POST /applications`.

## Требования к методу

- **C-1.** Тело: learnerId, courseId, cohortId, decision, eligibilityId — строки.
- **C-2.** При ALLOWED + непустом eligibilityId → 201, applicationId + applicationStatus = REGISTERED.
- **C-3.** При неподтверждённом допуске → 422.
- **C-4.** Некорректные данные → 422.
- **C-5.** X-Trace-Id обязателен в заголовке.

## Ответы

| HTTP | Поле | Тип | Обяз. | Пример |
|------|------|-----|-------|--------|
| 201 | applicationId | string | Да | app-42 |
| 201 | applicationStatus | string | Да | REGISTERED |

## Твой клиент

Вызови сервис D (POST /confirmations). Передай applicationId и applicationStatus из ответа C.

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8083/healthz
```
