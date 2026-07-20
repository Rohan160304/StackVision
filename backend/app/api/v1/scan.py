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
    
    result = create_scan(
    db,
    repository
)

    return {
    "message": "Scan completed",
    "scan_id": str(result["scan"].id),
    "technologies": result["technologies"],
}