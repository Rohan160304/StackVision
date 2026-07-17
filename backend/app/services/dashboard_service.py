from sqlalchemy.orm import Session

from app.models.repository import Repository
from app.models.scan import Scan
from app.models.technology import Technology
from sqlalchemy import func


def get_dashboard(db: Session):
    total_repositories = db.query(Repository).count()
    total_scans = db.query(Scan).count()
    total_technologies = db.query(Technology).count()

    return {
        "total_repositories": total_repositories,
        "total_scans": total_scans,
        "total_technologies": total_technologies,
    }


def get_scan_history(db: Session):
    return (
        db.query(Scan)
        .order_by(Scan.started_at.desc())
        .all()
    )


def get_technology_summary(db: Session):
    return (
        db.query(
            Technology.name,
            func.count(Technology.id).label("count"),
        )
        .group_by(Technology.name)
        .order_by(func.count(Technology.id).desc())
        .all()
    )
def get_repository_history(db: Session):
    return (
        db.query(Repository)
        .order_by(Repository.created_at.desc())
        .all()
    )
def get_recent_scans(db: Session, limit: int = 5):
    return (
        db.query(Scan)
        .order_by(Scan.started_at.desc())
        .limit(limit)
        .all()
    )