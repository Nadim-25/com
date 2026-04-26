from sqlmodel import SQLModel, Field
from typing import Optional

class User(SQLModel, table=True):
    __tablename__ = "users"

    id: int | None = Field(default=None, primary_key=True)
    fullName: str
    userName: str
    email: str
    cif: int
    role: str = Field(default="user")
    password: str
    is_active: bool = Field(default=False)
    verify_token: str | None = Field(default=None)

