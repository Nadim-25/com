from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    fullName: str
    userName: str
    email: EmailStr
    cif: int
    password: str

class UserRead(BaseModel):
    id: int
    fullName: str
    userName: str
    email: EmailStr
    cif: int
    role: str
    is_active: bool
    verify_token: str

    class Config:
        from_attributes = True

class LoginSchema(BaseModel):
    email: str
    password: str

    
