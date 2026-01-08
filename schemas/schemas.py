from pydantic import BaseModel, Field


class CreateTodo(BaseModel):
    title: str = Field(example="Write FastAPI Todo App")


class TodoResponse(BaseModel):
    id: int
    title: str = Field(example="Write FastAPI Todo App")
    completed: bool = Field(example=False)

    class Config:
        from_attributes = True
