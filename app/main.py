"""FastAPI Todo CRUD application."""

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app.database import Base, engine, get_db
from app.models import Todo
from app.schemas import TodoCreate, TodoRead, TodoUpdate

app = FastAPI(
    title="Todo API with Full Pydantic Models",
    description="A beginner-friendly FastAPI project for learning CRUD and Pydantic.",
    version="0.1.0",
)

Base.metadata.create_all(bind=engine)

DbSession = Annotated[Session, Depends(get_db)]


@app.get("/", tags=["Health"])
def read_root() -> dict[str, str]:
    """Return a small health message for beginners testing the server."""

    return {"message": "Todo API is running"}


@app.post("/todos", response_model=TodoRead, status_code=status.HTTP_201_CREATED, tags=["Todos"])
def create_todo(todo: TodoCreate, db: DbSession) -> Todo:
    """Create a new todo item."""

    new_todo = Todo(**todo.model_dump())
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo


@app.get("/todos", response_model=list[TodoRead], tags=["Todos"])
def get_todos(db: DbSession) -> list[Todo]:
    """Return all todo items."""

    return db.query(Todo).order_by(Todo.id).all()


@app.get("/todos/{todo_id}", response_model=TodoRead, tags=["Todos"])
def get_todo(todo_id: int, db: DbSession) -> Todo:
    """Return one todo by id."""

    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


@app.put("/todos/{todo_id}", response_model=TodoRead, tags=["Todos"])
def update_todo(todo_id: int, todo_update: TodoUpdate, db: DbSession) -> Todo:
    """Update an existing todo item."""

    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")

    for field, value in todo_update.model_dump(exclude_unset=True).items():
        setattr(todo, field, value)

    db.commit()
    db.refresh(todo)
    return todo


@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Todos"])
def delete_todo(todo_id: int, db: DbSession) -> None:
    """Delete a todo item."""

    todo = db.get(Todo, todo_id)
    if todo is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    db.delete(todo)
    db.commit()
