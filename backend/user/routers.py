from fastapi import APIRouter, Depends, HTTPException, Request
from sqlmodel import Session, select
import jwt
from pwdlib import PasswordHash
from user.schemas import UserCreate, LoginSchema
from user.models import User
from utils.database import get_session
from datetime import datetime, timedelta
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError


SECRET_KEY = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

user_router = APIRouter(prefix="/auth", tags=["Users"])

password_hash = PasswordHash.recommended()

def get_password_hash(password):
    return password_hash.hash(password)

def verify_password(plain_password, hashed_password):
    return password_hash.verify(plain_password, hashed_password)

@user_router.post("/register")
def register(body:UserCreate, db:Session = Depends(get_session)):
    existing_user = db.exec(
        select(User).where(User.email == body.email)
    ).first()

    if existing_user:
        raise HTTPException(400, detail = "User Already Exist")
    
    password_hash = get_password_hash(body.password)

    new_user = User(
        fullName = body.fullName,
        userName = body.userName,
        email = body.email,
        cif = body.cif,
        password = password_hash
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@user_router.post("/login")
def login_user(body:LoginSchema, db:Session = Depends(get_session)):
    user = db.exec(
        select(User).where(User.email == body.email)
    ).first()

    if not user:
        raise HTTPException("Wrong CredentialUN")
    
    if not verify_password(body.password, user.password):
        raise HTTPException("Wrong CredentialPW")
    
    exp_time = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    token = jwt.encode({"_id": user.id, "role":user.role, "exp": exp_time.timestamp()}, SECRET_KEY, ALGORITHM)
    return {
    "access_token": token,
    "token_type": "bearer"
    }


@user_router.get("/is-auth")
def is_authenticated(request: Request, db:Session = Depends(get_session)):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=401, detail="No token")

        token = token.split(" ")[-1]

        data = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = data.get("_id")

        user = db.exec(select(User).where(User.id == user_id)).first()
        
        if not user:
            raise HTTPException(status_code=401, detail="User not found")

        return user

    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")

    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
    
@user_router.post("/logout")
def logout():
    return {"message": "Logout successful"}    