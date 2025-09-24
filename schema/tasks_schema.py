from uuid import UUID
from pydantic import BaseModel
from projects_schema import Project
from datetime import datetime

class Task(BaseModel):
    id: UUID | int
    project_id: Project(BaseModel)
    title: str | None
    priority: int
    completed: bool
    due_date: datetime     