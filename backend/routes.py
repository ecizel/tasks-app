from fastapi import FastAPI, APIRouter, HTTPException, Path
from pydantic import BaseModel, Field
from enum import Enum
from datetime import date

class TaskStatus(str, Enum):
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"

class Task(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(default="", min_length=3, max_length=25)
    description: str = Field(default="", max_length=100)
    status: TaskStatus = TaskStatus.IN_PROGRESS
    priority: int = Field(default=1, gt=0, le=3)
    due_date: date

router = APIRouter(prefix="/tasks", tags=["tasks"])

tasks = [
        {"id": 1, "title": "Task 1", "description": "Description 1", "status": "In Progress", "priority": 1, "due_date": "2026-07-25"},
        {"id": 2, "title": "Task 2", "description": "Description 2", "status": "Completed", "priority": 2, "due_date": "2026-07-29"},
        {"id": 3, "title": "Task 3", "description": "Description 3", "status": "In Progress", "priority": 3, "due_date": "2026-07-30"},
        {"id": 4, "title": "Task 4", "description": "Description 4", "status": "Completed", "priority": 3, "due_date": "2026-07-31"},
        {"id": 5, "title": "Task 5", "description": "Description 5", "status": "In Progress", "priority": 2, "due_date": "2026-08-05"},
        {"id": 6, "title": "Task 6", "description": "Description 6", "status": "Completed", "priority": 1, "due_date": "2026-08-06"},
        {"id": 7, "title": "Task 7", "description": "Description 7", "status": "In Progress", "priority": 1, "due_date": "2026-08-07"},
        {"id": 8, "title": "Task 8", "description": "Description 8", "status": "Completed", "priority": 2, "due_date": "2026-08-08"},
        {"id": 9, "title": "Task 9", "description": "Description 9", "status": "In Progress", "priority": 2, "due_date": "2026-08-09"},
        {"id": 10, "title": "Task 10", "description": "Description 10", "status": "Completed", "priority": 3, "due_date": "2026-08-10"},
    ]

@router.get("/", response_model=list[Task])
async def read_tasks():
    return tasks

@router.get("/{id}", response_model=Task)
async def read_task(id: int = Path(gt=0)):
    if id > len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    return tasks[id - 1]

@router.delete("/{id}", response_model=None)
async def delete_task(id: int = Path(gt=0)):
    if id > len(tasks):
        raise HTTPException(status_code=404, detail="Task not found")
    tasks.pop(id - 1)
    return None