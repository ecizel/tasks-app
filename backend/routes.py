from fastapi import FastAPI, APIRouter, HTTPException, Path, Depends
from pydantic import BaseModel, Field, ConfigDict
from enum import Enum
from datetime import date
from database import get_db, get_tasks, get_task, add_task, update_task, delete_task

class TaskStatus(str, Enum):
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"

class TaskCreate(BaseModel):
    title: str = Field(default="", min_length=3, max_length=25)
    description: str = Field(default="", max_length=100)
    status: TaskStatus = TaskStatus.IN_PROGRESS
    priority: int = Field(default=1, gt=0, le=3)
    due_date: date = date.today()

class Task(TaskCreate):
    id: int = Field(gt=0)

router = APIRouter(prefix="/tasks", tags=["tasks"])

# Initialize the tasks list
@router.get("/create-tasks", response_model=None)
def create_tasks(db=Depends(get_db)):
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
    for task in tasks:
        add_task(db, task)
    return {"message": "Tasks created successfully"}

# Read all tasks
@router.get("/", response_model=list[Task])
def read_all(db=Depends(get_db)):
    return get_tasks(db)

# Read a task by ID
@router.get("/{id}", response_model=Task)
def read(id: int = Path(gt=0), db=Depends(get_db)):
    task = get_task(db, id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

# Create a task
@router.post("/", response_model=Task)
def create(task: TaskCreate, db=Depends(get_db)):
    new_task = add_task(db, task)
    return new_task

# Update a task by ID
@router.put("/{id}", response_model=Task)
def update(task_data: TaskCreate, id: int = Path(gt=0), db=Depends(get_db)):
    # Check if id exists
    db_task= get_task(db, id)
    if db_task is None:
        raise HTTPException(status_code=404, detail="Task not found")

    updated_task = update_task(db, id, task_data)
    return updated_task

# Delete a task by ID
@router.delete("/{id}", response_model=None)
def delete(id: int = Path(gt=0), db=Depends(get_db)):
    delete_task(db, id)
    return {"message": "Task deleted successfully"}

