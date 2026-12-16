# API_CONTRACT.md — Единый контракт API «Омскодоку: Пасьянс»

Базовый URL: `http://localhost:8000` (на фронтенде все запросы идут через префикс `/api`).
Авторизация: `Authorization: Bearer <access_token>`.

---

## 1. Система
### `GET /api/health`
Проверка работоспособности сервиса.
- **Response `200`:**
```json
{
  "status": "ok",
  "service": "omskodoku-backend"
}
```

---

## 2. Аутентификация и пользователи (`backend/app/auth/`)
### `POST /api/auth/login`
Вход пользователя и получение JWT-токена.
- **Request:**
```json
{
  "username": "mentor",
  "password": "secret"
}
```
- **Response `200`:**
```json
{
  "access_token": "<jwt>",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "mentor",
    "full_name": "Иванов И.И.",
    "role": "mentor"
  }
}
```
Возможные значения `role`: `"participant"`, `"student"`, `"editor"`, `"qa"`, `"mentor"`, `"admin"`.

### `GET /api/users`
Список пользователей системы (доступно администратору / координатору).
- **Response `200`:**
```json
{
  "items": [
    {
      "id": 1,
      "username": "mentor",
      "full_name": "Иванов И.И.",
      "role": "mentor",
      "is_active": true
    }
  ],
  "total": 1
}
```

---

## 3. Мероприятия (`backend/app/events/`)
### `GET /api/events`
Список мероприятий (поддерживает query-параметры `status`, `month`, `search`).
- **Response `200`:**
```json
{
  "items": [
    {
      "id": 1,
      "number_in_plan": "1.",
      "month_group": "Сентябрь 2027 г.",
      "title": "Организация участия в онлайн-уроке «Искусственный интеллект в отраслях»",
      "planned_dates": "18 сентября - 8 октября 2027 г.",
      "participants": "Обучающиеся 1 – 11 кл.",
      "description": "Краткое описание мероприятия...",
      "responsible": "Министерство образования",
      "status": "approved",
      "approved_by": 1,
      "approved_at": "2026-12-16T12:00:00Z"
    }
  ],
  "total": 1
}
```
Возможные значения `status`: `"draft"`, `"pending"`, `"approved"`, `"rejected"`.

### `POST /api/events/upload`
Загрузка файла `Приложение 1.docx` (`multipart/form-data`, поле `file`).
- **Response `200`:**
```json
{
  "imported_count": 25,
  "status": "ok"
}
```

### `POST /api/events/{id}/approve`
Одобрение (или отклонение) мероприятия наставником/администратором.
- **Request:**
```json
{
  "approved": true,
  "comment": "Проверено, соответствует плану"
}
```
- **Response `200`:**
```json
{
  "id": 1,
  "status": "approved",
  "approved_by": 1,
  "approved_at": "2026-12-16T12:00:00Z"
}
```

---

## 4. ИТ-компании и рейтинг (`backend/app/rating/`)
### `GET /api/companies`
Список аккредитованных ИТ-компаний с рассчитанным рейтингом (поддерживает `search`, `status`, `limit`, `offset`).
- **Response `200`:**
```json
{
  "items": [
    {
      "id": 6520,
      "name_organization": "ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ ...",
      "ogrn": "1167456...",
      "inn": "7449130093",
      "date_record": "2016-11-15",
      "date_decision": "2016-11-15",
      "number_decision": "№ 560",
      "status": "Действующая",
      "rating_score": 84.5
    }
  ],
  "total": 1
}
```

### `POST /api/companies/sync`
Синхронизация реестра компаний из `data/Приложение 2.csv` (или загруженного CSV-файла).
- **Response `200`:**
```json
{
  "processed": 1000,
  "created": 950,
  "updated": 50,
  "status": "ok"
}
```

### `GET /api/rating/weights`
Получение текущих весовых коэффициентов расчёта рейтинга.
- **Response `200`:**
```json
{
  "weights": {
    "active_status": 0.4,
    "accreditation_age": 0.3,
    "events_participation": 0.3
  }
}
```

### `PUT /api/rating/weights`
Обновление весовых коэффициентов расчёта рейтинга (сумма весов = `1.0`).
- **Request / Response `200`:**
```json
{
  "weights": {
    "active_status": 0.5,
    "accreditation_age": 0.25,
    "events_participation": 0.25
  }
}
```
