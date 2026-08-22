import uuid
from datetime import datetime

from sqlalchemy import Integer, String, Text, ForeignKey, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class GameRequirement(Base):
    __tablename__ = "game_requirements"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    game_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("games.id", ondelete="CASCADE"), nullable=False)
    requirement_type: Mapped[str] = mapped_column(String(20), nullable=False)  # 'minimum'|'recommended'
    os: Mapped[str | None] = mapped_column(String(100), nullable=True)
    cpu: Mapped[str | None] = mapped_column(String(255), nullable=True)
    gpu: Mapped[str | None] = mapped_column(String(255), nullable=True)
    ram_gb: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    storage_gb: Mapped[int | None] = mapped_column(Integer, nullable=True)
    directx_version: Mapped[str | None] = mapped_column(String(10), nullable=True)
    raw_text: Mapped[str | None] = mapped_column(Text, nullable=True)

    game = relationship("Game")