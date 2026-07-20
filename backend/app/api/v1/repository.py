from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.dependencies import get_current_user
from app.database.database import get_db
from app.schemas.repository import (
    RepositoryCreate,
    RepositoryResponse,
)
from app.services.repository_service import (
    create_repository,
    get_repositories,
    delete_repository,
)

router = APIRouter(
    prefix="/api/v1/repositories",
    tags=["Repositories"],
)


@router.post("", response_model=RepositoryResponse)
def add_repository(
    repository: RepositoryCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user),
):
    try:
        github_url = str(repository.github_url)

        parts = github_url.rstrip("/").split("/")

        owner = parts[-2]
        repository_name = parts[-1]

        return create_repository(
            db=db,
            user_id=current_user["sub"],
            github_url=github_url,
            owner=owner,
            repository_name=repository_name,
        )

    except Exception as e:
        print("ERROR:", repr(e))
        raise

        owner = parts[-2]
        repository_name = parts[-1]

        return create_repository(
            db=db,
            user_id=current_user["sub"],
            github_url=github_url,
            owner=owner,
            repository_name=repository_name,
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e),
        )


@router.get("", response_model=list[RepositoryResponse])
def list_repositories(
    db: Session = Depends(get_db),
):
    return get_repositories(db)


@router.delete("/{repository_id}")
def remove_repository(
    repository_id: str,
    db: Session = Depends(get_db),
):
    repository = delete_repository(
        db,
        repository_id,
    )

    if not repository:
        raise HTTPException(
            status_code=404,
            detail="Repository not found",
        )

    return {
        "message": "Repository deleted successfully",
    }