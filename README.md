# EdTech — Вариант C. Заявки

Ты отвечаешь за сервис **«Заявки»**. Твоя задача — реализовать метод `POST /applications`, написать HTTP-клиент для вызова сервиса D, и провести реверс-инжиниринг сервиса D.

## Задание

### 1. Реализуй свой метод

Метод: `POST /applications`

**Требования:**

- **C-1.** Тело запроса требует строковые learnerId, courseId, cohortId, decision и eligibilityId.
- **C-2.** При ALLOWED и непустом eligibilityId → 201, applicationId и applicationStatus = REGISTERED.
- **C-3.** При неподтверждённом допуске → 422.
- **C-4.** При некорректных входных данных → 422.
- **C-5.** X-Trace-Id обязателен во входном HTTP-заголовке.

Опишите JSON-ошибку 422 и пример в OpenAPI.

**Входные данные:**

| Поле | Тип | Обяз. | Пример |
|------|-----|-------|--------|
| X-Trace-Id (header) | string | Да | trace-edtech-001 |
| learnerId | string | Да | learner-001 |
| courseId | string | Да | course-17 |
| cohortId | string | Да | cohort-12 |
| decision | string | Да | ALLOWED |
| eligibilityId | string | Да | elig-71 |

**Ответы:**

| HTTP | Поле | Тип | Обяз. | Пример |
|------|------|-----|-------|--------|
| 201 | applicationId | string | Да | app-42 |
| 201 | applicationStatus | string | Да | REGISTERED |

**Нефункциональные требования:**

| НФТ | Требование |
|-----|-----------|
| Наблюдаемость | Зафиксируй X-Trace-Id, HTTP-метод, путь, статус и длительность в мс |
| Таймаут | Предельное время ожидания ответа соседнего API — 3 с |
| Учебные данные | Используй синтетические данные |

### 2. Напиши HTTP-клиент для вызова сервиса D

Клиент команды C вызывает `POST /confirmations` сервиса D.

Передай applicationId и applicationStatus из фактического ответа сервиса C.

URL сервиса D передаётся через `NEIGHBOR_URL`.

### 3. Интеграция через ngrok

1. Запусти свой сервис: `docker compose up --build -d`
2. Пробрось наружу: `ngrok http 8083`
3. Отправь свой ngrok URL команде B (они вызывают тебя)
4. Получи URL сервиса D от команды D
5. Вызови D: `echo '{"applicationId":"app-abc","applicationStatus":"REGISTERED","traceId":"trace-001"}' | NEIGHBOR_URL=https://D_URL python clients/team-c/client.py`

### 4. Реверс-инжиниринг сервиса D

После вызова реального сервиса D через ngrok, восстанови 3–5 требований к его методу `POST /confirmations`.

**Как провести:**

1. **Сначала** — только трасса вызова D и возможность контрольного вызова
2. **Затем** — сверка с опубликованным OpenAPI сервиса D
3. **После сдачи черновика** — раскрытие карточки D

**Для каждого требования укажи:**
- Формулировку
- Уровень уверенности (высокий / средний / низкий)
- Доказательство: трасса, OpenAPI, или контрольный запрос

**Пример:**
> Команда C видела, что при передаче applicationId + REGISTERED сервис D вернул 201 с confirmationId и status = CONFIRMED. Из одного успешного ответа нельзя установить, что происходит при статусе отличном от REGISTERED.

**Что сдать:**
- Покажите регистрацию заявки и HTTP 422 при неподтверждённом допуске
- Код, сгенерированный OpenAPI и трассу вызова D
- Восстановленные требования (3–5 штук) со ссылками на доказательства
- Минимум один открытый вопрос
- Отметь: какие правила обнаружились только при раскрытии карточки D

## Запуск

```bash
docker compose up --build -d
curl http://localhost:8083/healthz
curl http://localhost:8083/openapi.json
```

## Фикстуры

| Профиль | courseCode | learnerId | Ожидание для C |
|---------|-----------|-----------|----------------|
| happy | SYS-API | learner-001 | ALLOWED → REGISTERED |
| happy2 | SYS-API | learner-003 | ALLOWED → REGISTERED |
| denied | SYS-API | learner-002 | DENIED → C не вызывается |
