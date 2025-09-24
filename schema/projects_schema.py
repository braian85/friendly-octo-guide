from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class Project(BaseModel):
    id: UUID | int
    name: str | None
    description: str
    created_at: datetime