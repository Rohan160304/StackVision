from sqlalchemy.orm import Session

from app.models.scan import Scan
from app.models.technology import Technology


def get_repository_details(db: Session, repository_id):
    latest_scan = (
        db.query(Scan)
        .filter(Scan.repository_id == repository_id)
        .order_by(Scan.completed_at.desc())
        .first()
    )

    technologies = []

    if latest_scan:
        technologies = (
            db.query(Technology)
            .filter(Technology.scan_id == latest_scan.id)
            .all()
        )

    return {
        "latest_scan": latest_scan,
        "technologies": technologies,
    }