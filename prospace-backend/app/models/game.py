import uuid
from datetime import date, datetime

from sqlalchemy import Date, DateTime, Integer, String, Text, SmallInteger
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base
from app.models.reference import game_genres, game_platforms, game_developers, game_publishers, game_tags


class Game(Base):
    __tablename__ = "games"

    id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    rawg_id: Mapped[int | None] = mapped_column(Integer, unique=True, index=True, nullable=True)
    igdb_id: Mapped[int | None] = mapped_column(Integer, unique=True, index=True, nullable=True)
    slug: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    release_date: Mapped[date | None] = mapped_column(Date, nullable=True)
    esrb_rating: Mapped[str | None] = mapped_column(String(20), nullable=True)
    metacritic_score: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    cover_image_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    background_image_url: Mapped[str | None] = mapped_column(Text, nullable=True)
    average_playtime: Mapped[int | None] = mapped_column(SmallInteger, nullable=True)
    search_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=datetime.utcnow, onupdate=datetime.utcnow)
    deleted_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), nullable=True)

    genres = relationship("Genre", secondary=game_genres)
    platforms = relationship("Platform", secondary=game_platforms)
    developers = relationship("Developer", secondary=game_developers)
    publishers = relationship("Publisher", secondary=game_publishers)
    tags = relationship("Tag", secondary=game_tags)