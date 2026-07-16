from fastapi import APIRouter, HTTPException

from app.schemas.github import GitHubRepositoryResponse
from app.services.github_service import get_repository

router = APIRouter(
    prefix="/api/v1/github",
    tags=["GitHub"],
)


@router.get(
    "/{owner}/{repo}",
    response_model=GitHubRepositoryResponse,
)
async def repository(owner: str, repo: str):
    try:
        return await get_repository(owner, repo)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )