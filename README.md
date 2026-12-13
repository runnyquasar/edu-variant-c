# EdTech — Вариант C. Заявки

Ты отвечаешь за сервис **«Заявки»**. Твоя задача — реализовать метод `POST /applications`.

## Требования

- **C-1.** Тело: learnerId, courseId, cohortId, decision, eligibilityId — строки.
- **C-2.** При ALLOWED + непустом eligibilityId → 201, applicationId + applicationStatus = REGISTERED.
- **C-3.** При неподтверждённом допуске → 422.
- **C-4.** Некорректные данные → 422.
- **C-5.** X-Trace-Id обязателен в заголовке.

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8083/healthz
```

## Интеграция с соседом (команда D)

### 1. Пробрось свой сервис наружу
```bash
ngrok http 8083
```
Отправь URL команде B.

### 2. Получи URL сервиса D
Команда D пришлёт URL. Например: `https://jkl012.ngrok-free.app`

### 3. Вызови реальный сервис D
```bash
echo '{"applicationId":"app-abc123","applicationStatus":"REGISTERED","traceId":"trace-001"}' | \
  NEIGHBOR_URL=https://jkl012.ngrok-free.app python clients/team-c/client.py
```
