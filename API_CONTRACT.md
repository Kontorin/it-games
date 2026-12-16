# API_CONTRACT.md — Единый контракт БД и API «Омскодоку: Пасьянс»

Базовый URL: `http://localhost:8000` (на фронтенде все запросы идут через префикс `/api`).
Авторизация: `Authorization: Bearer <access_token>`. При отсутствии токена пользователь считается `guest`.

---

## 1. Схема БД (`data/omskodoku.db`)

### Дополнительное ТЗ
- `users`: `id`, `username`, `password_hash`, `role` (`guest` | `partner` | `moderator` | `admin`), `full_name`
- `events`: `id`, `title`, `date_start`, `date_end`, `month_label`, `target_audience`, `description`, `organizer`, `status` (`approved` | `pending`), `created_by`
- `companies`: `id`, `inn`, `name`, `region`, `accreditation_status`, `rating_score`
- `rating_weights`: `w_total_events`, `w_last_year_events`, `w_total_days`, `w_last_year_days`, `w_unique_audiences`

### Базовый проект «Омскодоку: Пасьянс» (судоку 3×3)
- `cards`: `id`, `title`, `row_cat`, `col_cat`, `it_domain`, `explanation`, `source_url`, `status`
- `grids`: `id`, `play_date`, `row_cats_json`, `col_cats_json`, `deck_json`, `is_solvable`
- `game_sessions`: `id`, `user_id`, `grid_id`, `status`, `solve_time_sec`, `moves_count`
- `session_moves`: `id`, `session_id`, `card_id`, `cell_row`, `cell_col`, `is_correct`
- `user_stats`: `user_id`, `games_played`, `wins_count`, `avg_solve_time_sec`, `best_solve_time_sec`, `intellect_rating`, `current_streak_days`

---

## 2. Система (`backend/app/main.py`)
### `GET /api/health`
- **Response `200`:** `{"status": "ok", "service": "omskodoku-backend"}`

---

## 3. Авторизация и пользователи (`backend/app/auth/`)
Тестовые учётные записи сидера: `admin / admin123`, `moderator / mod123`, `partner / part123`.

### `POST /api/auth/login`
- **Request:** `{"username": "admin", "password": "admin123"}`
- **Response `200`:**
```json
{
  "access_token": "<jwt>",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "username": "admin",
    "full_name": "Администратор",
    "role": "admin"
  }
}
```

### `GET /api/users` *(только `admin`)*
- **Response `200`:** `{"items": [{"id": 1, "username": "admin", "full_name": "...", "role": "admin"}], "total": 1}`

### `POST /api/users` *(только `admin`, самостоятельной регистрации нет)*
- **Request:** `{"username": "partner2", "password": "secret", "full_name": "ООО Тест", "role": "partner"}`
- **Response `201`:** `{"id": 4, "username": "partner2", "full_name": "ООО Тест", "role": "partner"}`

---

## 4. Календарь мероприятий (`backend/app/events/`)
### `GET /api/events` *(доступно `guest` без токена)*
Возвращает только `approved` мероприятия; поддерживает поиск и фильтрацию по аналитическим полям (`search`, `month_label`, `target_audience`, `organizer`, `date_from`, `date_to`).
- **Response `200`:**
```json
{
  "items": [
    {
      "id": 1,
      "title": "Онлайн-урок «Искусственный интеллект в отраслях»",
      "date_start": "2027-09-18",
      "date_end": "2027-10-08",
      "month_label": "Сентябрь 2027 г.",
      "target_audience": "Обучающиеся 1–11 кл.",
      "description": "...",
      "organizer": "Министерство образования",
      "status": "approved",
      "is_recommended": false
    }
  ],
  "total": 1,
  "nearest_event_id": 1
}
```
`is_recommended: true`, если `organizer` входит в ТОП-10 компаний.

### `POST /api/events` и `PUT /api/events/{id}` *(только `moderator`)*
Добавление и редактирование мероприятия.

### `POST /api/events/upload` *(только `partner`)*
Импорт мероприятий из CSV/JSON-шаблона; сохраняет записи со статусом `pending`.
- **Response `200`:** `{"imported_count": 3, "status": "pending"}`

### `GET /api/events/pending` *(только `moderator`)*
Очередь заявок партнёров со статусом `pending`.

### `PATCH /api/events/{id}/approve` *(только `moderator`)*
Переводит заявку из `pending` в `approved`.
- **Response `200`:** `{"id": 10, "status": "approved"}`

---

## 5. Рейтинг ТОП-10 ИТ-компаний Омска и статистика (`backend/app/rating/`)
### `GET /api/companies` *(доступно `guest` без токена)*
Отсортированный по убыванию `rating_score` список аккредитованных ИТ-компаний Омской области. Первые 10 имеют `is_top10: true`.
- **Response `200`:**
```json
{
  "items": [
    {
      "id": 1,
      "inn": "5500000001",
      "name": "ООО «ОмскИТ»",
      "region": "Омская область",
      "accreditation_status": "Действует",
      "rating_score": 92.4,
      "is_top10": true,
      "metrics": {
        "total_events": 12,
        "last_year_events": 6,
        "total_days": 24,
        "last_year_days": 10,
        "unique_audiences": 4
      }
    }
  ],
  "total": 1
}
```

### `POST /api/companies/sync` *(только `admin`)*
Актуализация реестра компаний из `data/Приложение 2.csv`.

### `GET /api/rating/weights` и `PUT /api/rating/weights` *(только `admin`)*
Просмотр и обновление весов `w1..w5` с немедленным пересчётом рейтинга:
```json
{
  "weights": {
    "w_total_events": 0.2,
    "w_last_year_events": 0.25,
    "w_total_days": 0.15,
    "w_last_year_days": 0.2,
    "w_unique_audiences": 0.2
  }
}
```

### `GET /api/sudoku/stats`
Статистика игрока (`user_stats`):
```json
{
  "games_played": 5,
  "wins_count": 4,
  "avg_solve_time_sec": 84.5,
  "best_solve_time_sec": 52,
  "intellect_rating": 1135,
  "current_streak_days": 3
}
```

---

## 6. Игровой движок «Пасьянс дня 3×3» (`backend/app/sudoku/`)
### `GET /api/sudoku/daily`
Возвращает активную сетку 3×3 и колоду из 9 карточек:
```json
{
  "grid_id": 1,
  "play_date": "2026-12-16",
  "row_cats": ["ИИ", "Кибербезопасность", "Веб-разработка"],
  "col_cats": ["Python", "SQL", "1С"],
  "deck": [
    {
      "id": 1,
      "title": "PyTorch",
      "it_domain": "ИИ",
      "source_url": "https://example.org"
    }
  ]
}
```

### `POST /api/sudoku/move`
Проверка хода (свободная ячейка + совпадение `row_cat` и `col_cat` карты):
- **Request:** `{"session_id": 1, "grid_id": 1, "card_id": 1, "cell_row": 0, "cell_col": 0}`
- **Response `200`:**
```json
{
  "is_correct": true,
  "explanation": "PyTorch используется для задач ИИ и пишется на Python.",
  "game_status": "in_progress",
  "it_domain": "ИИ"
}
```
Возможные значения `game_status`: `"in_progress"`, `"won"`, `"deadlock"`.

### `POST /api/sudoku/cards` и `PATCH /api/sudoku/cards/{id}/approve` *(только `moderator`)*
Добавление новой карточки судоку 3×3 и её одобрение.
