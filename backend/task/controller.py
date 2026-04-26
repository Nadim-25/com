from sqlmodel import Session
from task.schema import TaskCreate
from task.model import Task

def createTask(fromData: TaskCreate, db:Session):
    
    newTask = Task(
        taskName=fromData.taskName
    )
    db.add(newTask)
    db.commit()
    db.refresh(newTask)

    return newTask