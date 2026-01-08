from fastapi import FastAPI , status , Depends
from sqlalchemy.orm import Session
from backend.database.databse import Base , engine , SessionLocal
from backend.routes.routes import router as todo_router
from fastapi.middleware.cors import CORSMiddleware




app = FastAPI(title="Todo Fast api")
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/", status_code=status.HTTP_200_OK)
def root():
    return{
        "Message":"DB successfully connnected "
    }

app.include_router(todo_router)