from sqlalchemy.orm import Session

from app.models.repository import Repository


def create_repository(
    db: Session,
    user_id,
    github_url: str,
    owner: str,
    repository_name: str,
):
    repository = Repository(
        user_id=user_id,
        github_url=github_url,
        owner=owner,
        repository_name=repository_name,
    )

    db.add(repository)
    db.commit()
    db.refresh(repository)

    return repository