from pydantic import BaseModel


class GitHubRepositoryResponse(BaseModel):
    name: str
    full_name: str
    description: str | None
    language: str | None
    stargazers_count: int
    forks_count: int
    default_branch: str