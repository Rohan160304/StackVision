from datetime import datetime

import requests
from sqlalchemy.orm import Session

from app.models.scan import Scan
from app.models.technology import Technology
from app.services.technology_detector import detect_technologies


def create_scan(
    db: Session,
    repository,
):
    owner = repository.owner
    repo = repository.repository_name

    url = f"https://api.github.com/repos/{owner}/{repo}/contents"

    response = requests.get(url)

    if response.status_code != 200:
        raise ValueError("Unable to fetch repository.")

    data = response.json()

    files = []

    for item in data:
        files.append(item["name"])

    technologies = detect_technologies(files)

    if not technologies:
        technologies = ["Unknown"]

    scan = Scan(
        repository_id=repository.id,
        status="Completed",
        started_at=datetime.utcnow(),
        completed_at=datetime.utcnow(),
    )

    db.add(scan)
    db.commit()
    db.refresh(scan)

    for tech in technologies:
        db.add(
            Technology(
                scan_id=scan.id,
                name=tech,
                category="Framework",
                confidence=100,
            )
        )

    db.commit()

    return {
        "scan": scan,
        "technologies": technologies,
    }