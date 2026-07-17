from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.schemas.dashboard import DashboardResponse
from app.services.dashboard_service import (
    get_dashboard,
    get_scan_history,
)
from app.schemas.scan import ScanResponse
from app.schemas.technology import TechnologySummary
from app.services.dashboard_service import (
    get_dashboard,
    get_scan_history,
    get_technology_summary,
    get_repository_history,
    get_recent_scans,
)
from app.schemas.repository import RepositoryResponse

router = APIRouter(
    prefix="/api/v1/dashboard",
    tags=["Dashboard"],
)


@router.get("", response_model=DashboardResponse)
def dashboard(
    db: Session = Depends(get_db),
):
    return get_dashboard(db)

@router.get(
    "/scans",
    response_model=list[ScanResponse],
)
def scan_history(
    db: Session = Depends(get_db),
):
    return get_scan_history(db)

@router.get(
    "/technologies",
    response_model=list[TechnologySummary],
)
def technology_summary(
    db: Session = Depends(get_db),
):
    return get_technology_summary(db)

@router.get(
    "/repositories",
    response_model=list[RepositoryResponse],
)
def repository_history(
    db: Session = Depends(get_db),
):
    return get_repository_history(db)
@router.get(
    "/recent-scans",
    response_model=list[ScanResponse],
)
def recent_scans(
    db: Session = Depends(get_db),
):
    return get_recent_scans(db)