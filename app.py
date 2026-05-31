from flask import Flask, jsonify, request, render_template
import sqlite3
import os

app = Flask(__name__)

# Путь к файлу базы данных — рядом с app.py
DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tasks.db')


# ── Работа с базой данных ────────────────────────────────────────────────────

def get_db():
    """Открыть соединение с базой данных.
    row_factory позволяет обращаться к полям по имени: row['title']."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Создать таблицу задач при первом запуске, если её ещё нет."""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            title       TEXT    NOT NULL,
            description TEXT    NOT NULL DEFAULT '',
            done        INTEGER NOT NULL DEFAULT 0,
            created_at  TEXT    NOT NULL DEFAULT (datetime('now', 'localtime'))
        )
    ''')
    conn.commit()
    conn.close()


# ── Главная страница ─────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


# ── REST API ─────────────────────────────────────────────────────────────────

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Вернуть все задачи в виде JSON-массива, новые первыми."""
    conn = get_db()
    rows = conn.execute('SELECT * FROM tasks ORDER BY created_at DESC').fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])


@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Создать новую задачу.
    Ожидаемое тело запроса: {"title": "...", "description": "..."}"""
    data = request.get_json(silent=True) or {}

    title       = data.get('title', '').strip()
    description = data.get('description', '').strip()

    if not title:
        return jsonify({'error': 'Название задачи не может быть пустым'}), 400

    conn   = get_db()
    cursor = conn.execute(
        'INSERT INTO tasks (title, description) VALUES (?, ?)',
        (title, description)
    )
    conn.commit()
    # Возвращаем только что созданную запись
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (cursor.lastrowid,)).fetchone()
    conn.close()

    return jsonify(dict(task)), 201


@app.route('/api/tasks/<int:task_id>', methods=['PATCH'])
def update_task(task_id):
    """Обновить задачу (например, отметить выполненной: {"done": 1}).
    Можно менять любое поле: title, description, done."""
    conn = get_db()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()

    if task is None:
        conn.close()
        return jsonify({'error': 'Задача не найдена'}), 404

    data = request.get_json(silent=True) or {}

    # Берём новые значения из запроса, если нет — оставляем старые
    new_title = data.get('title',       task['title'])
    new_desc  = data.get('description', task['description'])
    new_done  = int(data.get('done',    task['done']))

    conn.execute(
        'UPDATE tasks SET title = ?, description = ?, done = ? WHERE id = ?',
        (new_title, new_desc, new_done, task_id)
    )
    conn.commit()

    updated = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()
    conn.close()

    return jsonify(dict(updated))


@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Удалить задачу по ID."""
    conn = get_db()
    task = conn.execute('SELECT * FROM tasks WHERE id = ?', (task_id,)).fetchone()

    if task is None:
        conn.close()
        return jsonify({'error': 'Задача не найдена'}), 404

    conn.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
    conn.commit()
    conn.close()

    return jsonify({'ok': True})


# ── Точка входа ──────────────────────────────────────────────────────────────

if __name__ == '__main__':
    init_db()  # Создаём таблицу, если её нет (при первом запуске)
    print('\n  Task Tracker →  http://127.0.0.1:5000\n')
    app.run(debug=True)
