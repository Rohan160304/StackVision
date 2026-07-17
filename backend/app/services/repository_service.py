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


def get_repositories(db: Session):
    return (
        db.query(Repository)
        .order_by(Repository.created_at.desc())
        .all()
    )
def delete_repository(
    db: Session,
    repository_id,
):
    repository = (
        db.query(Repository)
        .filter(Repository.id == repository_id)
        .first()
    )

    if not repository:
        return None

    db.delete(repository)
    db.commit()

    return repository