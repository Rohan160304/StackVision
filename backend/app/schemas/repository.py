from pydantic import BaseModel, HttpUrl
from uuid import UUID


class RepositoryCreate(BaseModel):
    github_url: HttpUrl


class RepositoryResponse(BaseModel):
    id: UUID
    github_url: HttpUrl
    repository_name: str
    owner: str

    class Config:
        from_attributes = True