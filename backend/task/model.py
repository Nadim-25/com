from sqlmodel import SQLModel, Field
from typing import Optional

class Task(SQLModel, table=True):
    __tablename__ = "tasks"

    id: int | None = Field(default=None, primary_key=True)
    taskName: str
    is_completed: bool = Field(default=False)