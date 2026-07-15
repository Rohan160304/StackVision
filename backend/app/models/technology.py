import uuid

from sqlalchemy import Column, ForeignKey, Integer, String
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base


class Technology(Base):
    __tablename__ = "technologies"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)

    scan_id = Column(
        UUID(as_uuid=True),
        ForeignKey("scans.id"),
        nullable=False
    )

    name = Column(String, nullable=False)

    category = Column(String, nullable=False)

    confidence = Column(Integer, nullable=False)

    scan = relationship(
        "Scan",
        back_populates="technologies"
    )
    evidence = relationship(
    "Evidence",
    back_populates="technology",
    cascade="all, delete-orphan"
)