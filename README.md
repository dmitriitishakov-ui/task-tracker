# Task Tracker

Трекер задач с REST API. Написан на Flask, данные хранятся в SQLite.

Сделан как портфолио-проект — показывает работу с Flask, REST API, базой данных и Fetch API на фронтенде.

---

## Стек

| Слой       | Технологии                                     |
|------------|------------------------------------------------|
| Backend    | Python 3 + Flask                               |
| База данных| SQLite (встроен в Python, ничего не нужно доп. устанавливать) |
| Frontend   | Vanilla HTML + CSS + JavaScript (без фреймворков) |
| API        | REST / JSON                                    |

---

## Что умеет

- Добавлять задачи (название + описание)
- Отмечать задачи выполненными — анимированное зачёркивание
- Удалять задачи с анимацией
- Фильтровать список: Все / Активные / Выполненные
- Сохранять данные в SQLite — после перезапуска ничего не теряется
- Всё работает без перезагрузки страницы (Fetch API)

---

## Установка и запуск

**1. Склонируй репозиторий**

```bash
git clone https://github.com/your-username/task-tracker.git
cd task-tracker
```

**2. Создай виртуальное окружение**

```bash
python -m venv venv
```

**3. Активируй его**

```bash
# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**4. Установи зависимости**

```bash
pip install -r requirements.txt
```

**5. Запусти**

```bash
python app.py
```

Открой в браузере: **http://127.0.0.1:5000**

> Файл базы данных `tasks.db` создаётся автоматически при первом запуске.

---

## REST API

| Метод    | Endpoint              | Тело запроса                                  | Описание           |
|----------|-----------------------|-----------------------------------------------|--------------------|
| `GET`    | `/api/tasks`          | —                                             | Все задачи         |
| `POST`   | `/api/tasks`          | `{"title": "...", "description": "..."}`      | Создать задачу     |
| `PATCH`  | `/api/tasks/<id>`     | `{"done": 1}` или `{"title": "новое имя"}`    | Обновить задачу    |
| `DELETE` | `/api/tasks/<id>`     | —                                             | Удалить задачу     |

### Примеры через curl

```bash
# Получить все задачи
curl http://localhost:5000/api/tasks

# Создать задачу
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Сделать домашку", "description": "Алгебра и физика"}'

# Отметить выполненной (id = 1)
curl -X PATCH http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"done": 1}'

# Удалить задачу (id = 1)
curl -X DELETE http://localhost:5000/api/tasks/1
```

### Пример ответа

```json
{
  "id": 1,
  "title": "Сделать домашку",
  "description": "Алгебра и физика",
  "done": 0,
  "created_at": "2025-01-15 14:30:00"
}
```

---

## Структура проекта

```
task_tracker/
├── app.py              # Flask: маршруты, работа с SQLite
├── templates/
│   └── index.html      # Интерфейс: HTML + CSS + JS в одном файле
├── tasks.db            # SQLite (создаётся автоматически)
├── requirements.txt
└── README.md
```

---

## Автор

Сделано в учебных целях. Flask, SQLite, REST API, Fetch API — всё с нуля, без ORM и тяжёлых фреймворков.
