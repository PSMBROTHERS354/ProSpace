import uuid
from sqlalchemy import Column, String, Integer, ForeignKey, Text
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.database.base import Base


class PCSpec(Base):
    __tablename__ = "pc_specs"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)

    cpu_name = Column(String, nullable=False)
    gpu_name = Column(String, nullable=False)
    ram_gb = Column(Integer, nullable=False)
    storage_gb = Column(Integer, nullable=True)
    storage_type = Column(String, nullable=True)
    os_name = Column(String, nullable=True)

    user = relationship("User", back_populates="pc_specs")


class CompatibilityCheck(Base):
    __tablename__ = "compatibility_checks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    game_id = Column(UUID(as_uuid=True), ForeignKey("games.id"), nullable=False)

    result = Column(String, nullable=False)
    confidence = Column(String, nullable=False)
    summary = Column(Text, nullable=True)
    details_json = Column(Text, nullable=True)

    user = relationship("User", back_populates="compatibility_checks")
    game = relationship("Game")