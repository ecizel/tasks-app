from pydantic import BaseModel, Field
from enum import Enum
from datetime import date

class TaskStatus(str, Enum):
    IN_PROGRESS = "In Progress"
    COMPLETED = "Completed"
    PENDING = "Pending"

class TaskBase(BaseModel):
    title: str = Field(min_length=3, max_length=25)
    description: str = Field(default="", max_length=100)
    status: TaskStatus = TaskStatus.PENDING
    priority: int = Field(default=1, gt=0, le=3)
    due_date: date = Field(default_factory=date.today)

class TaskCreate(TaskBase):
    pass

class Task(TaskBase):
    id: int = Field(gt=0)

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=3, max_length=25)
    description: str | None = Field(default=None, max_length=100)
    status: TaskStatus | None = None
    priority: int | None = Field(default=None, gt=0, le=3)
    due_date: date | None = None