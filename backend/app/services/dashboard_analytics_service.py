from sqlalchemy import func

from app.models.technology import Technology


def get_technology_statistics(db):
    result = (
        db.query(
            Technology.name,
            func.count(Technology.id).label("count"),
        )
        .group_by(Technology.name)
        .all()
    )

    return [
        {
            "name": row.name,
            "count": row.count,
        }
        for row in result
    ]