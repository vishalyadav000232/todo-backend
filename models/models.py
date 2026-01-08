from sqlalchemy import Column, Integer, String, Boolean
from backend.database.databse import Base


class Todo(Base):
    __tablename__ = "todos"
    id = Column(Integer , primary_key=True , index = True ,autoincrement=True)
    title = Column(String, nullable=False)
    completed = Column(Boolean, default=False)