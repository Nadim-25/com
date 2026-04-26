from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from utils.database import get_session
from task.model import Task
from task.schema import TaskCreate, TaskResponse, TaskUpdateSchema
from task import controller
from utils.helpers import is_authenticated

task_router = APIRouter(prefix="/task", tags=["Tasks"])


@task_router.post("/create", response_model=TaskResponse)
def create_task(fromData: TaskCreate, db: Session = Depends(get_session)):
    return controller.createTask(fromData, db)

@task_router.get("/", response_model=list[TaskResponse])
def all_task(db: Session = Depends(get_session), user = Depends(is_authenticated)):
    tasks = db.exec(select(Task)).all()
    return tasks

@task_router.get("/{task_id}")
def get_one_task(task_id:int, db: Session = Depends(get_session)):
    one_task = db.get(Task, task_id)
    return one_task

@task_router.put("/update/{task_id}")
def taskUpdate(formData:TaskUpdateSchema, task_id:int, db: Session = Depends(get_session)):
    single_task = db.get(Task, task_id)
    
    if not single_task:
        raise HTTPException(status_code=404, detail="Task Not Found")

    update_data = formData.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(single_task, field, value)

    db.commit()
    db.refresh(single_task)

    return {"data": single_task, "status": "Updated"}
