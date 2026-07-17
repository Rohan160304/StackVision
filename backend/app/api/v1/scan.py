from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.repository import Repository
from app.services.scan_service import create_scan

router = APIRouter(
    prefix="/api/v1/scans",
    tags=["Scans"],
)


@router.post("/{repository_id}")
def scan_repository(
    repository_id: str,
    db: Session = Depends(get_db),
):
    repository = (
        db.query(Repository)
        .filter(Repository.id == repository_id)
        .first()
    )

    if not repository:
        raise HTTPException(
            status_code=404,
            detail="Repository not found",
        )

    github_url = repository.github_url.lower()

    technologies = []

    if "react" in github_url:
        technologies.append("React")

    if "fastapi" in github_url:
        technologies.append("FastAPI")

    if "docker" in github_url:
        technologies.append("Docker")

    if "tailwind" in github_url:
        technologies.append("Tailwind CSS")

    if not technologies:
        technologies = [
            "Git",
            "GitHub",
        ]

    result = create_scan(
    db,
    repository,
)

    return {
    "message": "Scan completed",
    "scan_id": str(result["scan"].id),
    "technologies": result["technologies"],
}