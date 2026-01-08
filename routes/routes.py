from fastapi import APIRouter , HTTPException , status , Depends
from backend.schemas.schemas import TodoResponse , CreateTodo
from backend.services.services import get_todos , create_todo , delete_todo , marked_todo
from backend.database.databse import get_db
from sqlalchemy.orm import Session



router = APIRouter()


@router.get("/todo" , status_code=status.HTTP_200_OK )
def get_todo(db:Session=Depends(get_db)):
    return get_todos(db)

@router.post("/todos", response_model=TodoResponse , status_code=status.HTTP_201_CREATED)
def add_todo(todo: CreateTodo, db: Session = Depends(get_db)):
    return create_todo(db, todo)

@router.delete("/todos/{todo_id}")
def remove_todo(todo_id: int, db: Session = Depends(get_db)):
    todo = delete_todo(db, todo_id)
    if not todo:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Deleted successfully"}

@router.patch("/todos/{todo_id}/toggle",status_code=status.HTTP_202_ACCEPTED)
def mark_todo_complete(todo_id: int, db: Session = Depends(get_db)):
    return marked_todo(todo_id , db)
