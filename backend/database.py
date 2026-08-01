import sqlite3

DATABASE_URL = "tasks.db"

# Create the database if it doesn't exist
def init_db():
    with sqlite3.connect(DATABASE_URL) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                status TEXT DEFAULT 'pending',
                priority INTEGER DEFAULT 1,
                due_date TEXT
            )
        """)

# Context manager for handling database connections
def get_db():
    conn = sqlite3.connect(DATABASE_URL)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

# Get all tasks
def get_tasks(db):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    return [dict(row) for row in rows]

# Get a task by ID
def get_task(db, task_id):
    cursor = db.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()

    if row is None:
        return None
    
    return dict(row)

# Add a task
def add_task(db: sqlite3.Connection, task):
    cursor = db.cursor()
    task_data = task.model_dump()

    cursor.execute("""
        INSERT INTO tasks (title, description, status, priority, due_date)
        VALUES (:title, :description, :status, :priority, :due_date)
    """, task_data)
    task_id = cursor.lastrowid

    db.commit()
    return {**task_data, "id": task_id}

# Update a task
def update_task(db, task_id, task):
    cursor = db.cursor()
    task_data = task.model_dump(exclude_unset=True)
    if task_data is None:
        return None

    set_clause = ", ".join([f"{field} = :{field}" for field in task_data.keys()])

    task_data["id"] = task_id

    cursor.execute(f"""
        UPDATE tasks
        SET {set_clause}
        WHERE id = :id
    """, task_data)

    db.commit()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    return dict(cursor.fetchone())


# Delete a task
def delete_task(db, task_id):
    cursor = db.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    db.commit()

