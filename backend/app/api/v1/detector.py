from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.services.github_service import detect_repository_stack

router = APIRouter(
    prefix="/api/v1/detector",
    tags=["Technology Detection"],
)


@router.get("/{owner}/{repo}")
async def detect(
    owner: str,
    repo: str,
    db: Session = Depends(get_db),
):
    try:
        return await detect_repository_stack(
            db=db,
            owner=owner,
            repo=repo,
        )
    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e),
        )