from fastapi import FastAPI
from contextlib import asynccontextmanager
from utils.database import create_db_and_tables
from user.models import User  # IMPORTANT: ensure models are imported
from task.model import Task
from fastapi.middleware.cors import CORSMiddleware
from task.router import task_router
from user.routers import user_router



@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup logic
    create_db_and_tables()
    yield
    # Shutdown logic (optional)

app = FastAPI(lifespan=lifespan)

origins = [
    "http://localhost:3000",  # Next.js
    "http://127.0.0.1:3000"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(task_router)
app.include_router(user_router)