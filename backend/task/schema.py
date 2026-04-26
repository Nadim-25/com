from pydantic import BaseModel, EmailStr
from typing import Optional

class TaskCreate(BaseModel):
    taskName: str

class TaskResponse(BaseModel):
    id: int
    taskName: str
    is_completed: bool


class TaskUpdateSchema(BaseModel):
    taskName: Optional[str] = None
    is_completed: Optional[bool] = None     