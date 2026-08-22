from __future__ import annotations

from sqlalchemy import ForeignKey, Integer, String, Table, Column, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


game_genres = Table(
    "game_genres",
    Base.metadata,
    Column("game_id", ForeignKey("games.id", ondelete="CASCADE"), primary_key=True),
    Column("genre_id", ForeignKey("genres.id", ondelete="CASCADE"), primary_key=True),
)

game_platforms = Table(
    "game_platforms",
    Base.metadata,
    Column("game_id", ForeignKey("games.id", ondelete="CASCADE"), primary_key=True),
    Column("platform_id", ForeignKey("platforms.id", ondelete="CASCADE"), primary_key=True),
)

game_developers = Table(
    "game_developers",
    Base.metadata,
    Column("game_id", ForeignKey("games.id", ondelete="CASCADE"), primary_key=True),
    Column("developer_id", ForeignKey("developers.id", ondelete="CASCADE"), primary_key=True),
)

game_publishers = Table(
    "game_publishers",
    Base.metadata,
    Column("game_id", ForeignKey("games.id", ondelete="CASCADE"), primary_key=True),
    Column("publisher_id", ForeignKey("publishers.id", ondelete="CASCADE"), primary_key=True),
)

game_tags = Table(
    "game_tags",
    Base.metadata,
    Column("game_id", ForeignKey("games.id", ondelete="CASCADE"), primary_key=True),
    Column("tag_id", ForeignKey("tags.id", ondelete="CASCADE"), primary_key=True),
)


class Genre(Base):
    __tablename__ = "genres"
    __table_args__ = (UniqueConstraint("rawg_id", name="uq_genres_rawg_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    rawg_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    slug: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)


class Platform(Base):
    __tablename__ = "platforms"
    __table_args__ = (UniqueConstraint("rawg_id", name="uq_platforms_rawg_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    rawg_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)


class Developer(Base):
    __tablename__ = "developers"
    __table_args__ = (UniqueConstraint("rawg_id", name="uq_developers_rawg_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    rawg_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)


class Publisher(Base):
    __tablename__ = "publishers"
    __table_args__ = (UniqueConstraint("rawg_id", name="uq_publishers_rawg_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    rawg_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(255), unique=True, nullable=False)


class Tag(Base):
    __tablename__ = "tags"
    __table_args__ = (UniqueConstraint("rawg_id", name="uq_tags_rawg_id"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    rawg_id: Mapped[int | None] = mapped_column(Integer, nullable=True, index=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)