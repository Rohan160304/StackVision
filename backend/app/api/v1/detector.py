from fastapi import APIRouter, HTTPException

from app.services.github_service import detect_repository_stack

router = APIRouter(
    prefix="/api/v1/detector",
    tags=["Technology Detection"],
)


@router.get("/{owner}/{repo}")
async def detect(owner: str, repo: str):
    try:
        return await detect_repository_stack(owner, repo)
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )