from typing import Any

from pydantic import BaseModel, Field


class MissionStart(BaseModel):
    """Event payload to start a new autonomous mission."""

    mission_id: str = Field(..., description="Unique identifier for the mission")
    goal: str = Field(..., description="High-level goal description")
    repository_path: str = Field(..., description="Path to the repository to modify")
    context: dict[str, Any] | None = Field(default_factory=dict, description="Additional context")


class TaskAssignment(BaseModel):
    """Payload for assigning a task to a Coder Agent."""

    task_id: str
    mission_id: str
    description: str
    relevant_files: list[str]
    constraints: str | None = None


class TaskResult(BaseModel):
    """Result from a Coder Agent execution."""

    task_id: str
    mission_id: str
    status: str = Field(..., pattern="^(completed|failed)$")
    diff: str | None = None
    file_changes: list[str] = Field(default_factory=list)
    error_message: str | None = None


class ReviewResult(BaseModel):
    """Result from a Reviewer Agent."""

    mission_id: str
    approved: bool
    comments: list[str]
    suggested_changes: str | None = None
