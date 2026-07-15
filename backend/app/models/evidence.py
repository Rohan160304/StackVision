import uuid

from sqlalchemy import Column, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base


class Evidence(Base):
    __tablename__ = "evidence"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    technology_id = Column(
        UUID(as_uuid=True),
        ForeignKey("technologies.id"),
        nullable=False
    )

    file_path = Column(Text, nullable=False)

    matched_text = Column(Text, nullable=False)

    technology = relationship(
        "Technology",
        back_populates="evidence"
    )