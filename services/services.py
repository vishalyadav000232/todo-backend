from sqlalchemy.orm import Session
from ..models.models import Todo
from backend.schemas.schemas import CreateTodo
from typing import Dict , Any
from fastapi import HTTPException


# services.py
def create_todo(db: Session, todo):
    new_todo = Todo(
        title=todo.title,    # must be a string, NOT a method
        completed=False
    )
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo



def get_todos(db:Session):
    return db.query(Todo).all()

def delete_todo(db:Session , todo_id:int):
    todo = db.query(Todo).filter(Todo.id == todo_id).first()
    if todo:
        db.delete(todo)
        db.commit()
    return todo

def marked_todo(todo_id:int , db:Session):
    db_todo = db.query(Todo).filter(Todo.id == todo_id).first()

    if not db_todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    
    db_todo.completed = not db_todo.completed

    db.commit()
    db.refresh(db_todo)

    return db_todo