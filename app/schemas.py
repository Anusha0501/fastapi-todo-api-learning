"""Pydantic schemas for Todo request and response bodies."""

from pydantic import BaseModel, Field


class TodoBase(BaseModel):
    """Shared fields used by Todo create, update, and response models."""

    title: str = Field(..., min_length=1, max_length=100, description="Short todo title")
    description: str | None = Field(default=None, max_length=500, description="Optional details")
    completed: bool = Field(default=False, description="Whether the todo is done")


class TodoCreate(TodoBase):
    """Body model for creating a todo."""


class TodoUpdate(BaseModel):
    """Body model for updating a todo.

    All fields are optional so clients can update only the fields they want.
    """

    title: str | None = Field(default=None, min_length=1, max_length=100)
    description: str | None = Field(default=None, max_length=500)
    completed: bool | None = None


class TodoRead(TodoBase):
    """Response model returned by the API."""

    id: int

    model_config = {"from_attributes": True}
