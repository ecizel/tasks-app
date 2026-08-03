from app.repositories.task_repository import TaskRepository
from typing import Any
from fastapi import HTTPException, status
from app.schemas.task_schema import Task, TaskCreate, TaskUpdate

class TaskService:
    def __init__(self, repository: TaskRepository) -> None:
        self.repository = repository

    # The service knows about the repository and the schema (pydantic)
    # It will receive pydantic objects, make decisions
    # according to the business logic and return dicts
    # FastAPI will take care of turning them into Pydantic objects

    # It will know http exceptions because it a web API


    def get_all_tasks(self) -> list[dict[str, Any]]:
        return self.repository.get_all()

    def get_task_by_id(self, task_id: int) -> dict[str, Any]:
        task = self.repository.get_by_id(task_id)
        if task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )
        return task

    def create_task(self, task: TaskCreate) -> dict[str, Any]:
        payload = task.model_dump()
        created_task = self.repository.add(payload)
        return created_task

    def update_task(self, task: TaskUpdate, task_id: int) -> dict[str, Any]:
        payload = task.model_dump(exclude_unset=True)
        updated_task = self.repository.update(payload, task_id)

        if updated_task is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )
        return updated_task

    def delete_task(self, task_id: int) -> None:
        deleted = self.repository.delete(task_id)
        if not deleted:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Task with ID {task_id} not found."
            )