
import sqlite3
from typing import Any

class TaskRepository:
    def __init__(self, db: sqlite3.Connection) -> None:
        self.db = db

    # The repository doesn't know pydantic, only native python types
    # It will receive and return a dict

    def get_all(self) -> list[dict[str, Any]]:
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM tasks")
        rows = cursor.fetchall()

        return [dict(row) for row in rows]

    def get_by_id(self, task_id: int) -> dict[str, Any] | None:
        cursor = self.db.cursor()
        cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
        row = cursor.fetchone()

        if row is None:
            return None
        
        return dict(row)

    def add(self, task: dict[str, Any]) -> dict[str, Any]:
        cursor = self.db.cursor()
        cursor.execute("""
            INSERT INTO tasks (title, description, status, priority, due_date)
            VALUES (:title, :description, :status, :priority, :due_date)
        """, task)
        task_id = cursor.lastrowid
        self.db.commit()

        return {**task, "id": task_id}

    def update(self, task: dict[str, Any], task_id: int) -> dict[str, Any] | None:
        if task is None:
            return self.get_by_id(task_id)

        set_clause = ", ".join([f"{field} = :{field}" for field in task.keys()])
        payload = {**task, "id": task_id}

        cursor = self.db.cursor()
        cursor.execute(f"""
            UPDATE tasks
            SET {set_clause}
            WHERE id = :id
        """, payload)
        self.db.commit()

        return self.get_by_id(task_id)
    
    def delete(self, task_id: int) -> bool: 
        cursor = self.db.cursor()
        cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        self.db.commit()
        return cursor.rowcount > 0
