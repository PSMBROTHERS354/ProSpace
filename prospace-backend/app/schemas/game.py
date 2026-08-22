from pydantic import BaseModel
from typing import List


class GenreOut(BaseModel):
    id: int
    name: str
    slug: str


class PlatformOut(BaseModel):
    id: int
    name: str


class ImageOut(BaseModel):
    id: str
    url: str
    image_type: str


class VideoOut(BaseModel):
    id: str
    url: str
    video_type: str


class RequirementOut(BaseModel):
    id: str
    requirement_type: str
    raw_text: str | None = None


class GameListItem(BaseModel):
    id: str
    slug: str
    title: str
    release_date: str | None = None
    metacritic_score: int | None = None
    cover_image_url: str | None = None


class GameDetailOut(BaseModel):
    id: str
    slug: str
    title: str
    description: str | None = None
    release_date: str | None = None
    metacritic_score: int | None = None
    cover_image_url: str | None = None
    background_image_url: str | None = None
    average_playtime: int | None = None
    genres: List[GenreOut]
    platforms: List[PlatformOut]
    images: List[ImageOut]
    videos: List[VideoOut]
    requirements: List[RequirementOut]