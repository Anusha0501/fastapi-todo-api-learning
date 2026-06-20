"""Beginner-friendly Pydantic examples.

Run with:
    python docs/pydantic_examples.py
"""

from pydantic import BaseModel, Field, ValidationError


class SubTask(BaseModel):
    """Nested model used inside a Todo example."""

    title: str = Field(..., min_length=1)
    done: bool = False


class TodoExample(BaseModel):
    """Example model showing common Pydantic features."""

    title: str = Field(..., min_length=1, max_length=100)
    description: str | None = None
    priority: int = Field(default=3, ge=1, le=5)
    tags: list[str] = Field(default_factory=list)
    subtasks: list[SubTask] = Field(default_factory=list)


if __name__ == "__main__":
    valid_todo = TodoExample(
        title="Study Pydantic",
        priority=1,
        subtasks=[{"title": "Learn BaseModel"}, {"title": "Learn Field", "done": True}],
    )
    print(valid_todo.model_dump())

    try:
        TodoExample(title="", priority=10)
    except ValidationError as error:
        print(error)
