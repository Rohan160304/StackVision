from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class ScanResponse(BaseModel):
    id: UUID
    repository_id: UUID
    status: str
    started_at: datetime
    completed_at: datetime | None

    class Config:
        from_attributes = True