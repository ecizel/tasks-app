
from fastapi import APIRouter, HTTPException, Path, Depends, status
import sqlite3
from app.database import get_db
from app.schemas.task_schema import Task, TaskCreate, TaskUpdate
from app.services.task_service import TaskService
from app.repositories.task_repository import TaskRepository

router = APIRouter(prefix="/tasks", tags=["tasks"])

def get_task_service(db: sqlite3.Connection = Depends(get_db)) -> TaskService:
    repository = TaskRepository(db=db)
    return TaskService(repository=repository)

# Read all tasks
@router.get("/", response_model=list[Task], status_code=status.HTTP_200_OK)
def get_all_tasks(service: TaskService = Depends(get_task_service)):
    return service.get_all_tasks()

# Read a task by ID
@router.get("/{id}", response_model=Task, status_code=status.HTTP_200_OK)
def get_task_by_id(id: int = Path(gt=0), service: TaskService = Depends(get_task_service)):
    return service.get_task_by_id(id)

# Create a task
@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(task: TaskCreate, service: TaskService = Depends(get_task_service)):
    return service.create_task(task)

# Update a task by ID
@router.put("/{id}", response_model=Task, status_code=status.HTTP_200_OK)
def update_task(task_data: TaskUpdate, id: int = Path(gt=0), service: TaskService = Depends(get_task_service)):
    return service.update_task(task_data, id)

# Delete a task by ID
@router.delete("/{id}", response_model=None, status_code=status.HTTP_204_NO_CONTENT)
def delete_task(id: int = Path(gt=0), service: TaskService = Depends(get_task_service)):
    return service.delete_task(id)

