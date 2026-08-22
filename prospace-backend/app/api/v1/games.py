from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session, selectinload

from app.api.deps import get_db
from app.models.game import Game
from app.models.media import Image, Video
from app.models.requirements import GameRequirement
from app.schemas.game import (
    GameListItem,
    GameDetailOut,
    GenreOut,
    PlatformOut,
    ImageOut,
    VideoOut,
    RequirementOut,
)

router = APIRouter(prefix="/games", tags=["Games"])


@router.get("", response_model=list[GameListItem])
def list_games(
    db: Session = Depends(get_db),
    limit: int = Query(default=20, le=100),
    offset: int = Query(default=0, ge=0),
    search: str | None = None,
    has_requirements: bool = False,
):
    query = db.query(Game)

    if search:
        query = query.filter(Game.title.ilike(f"%{search}%"))

    if has_requirements:
        query = query.join(GameRequirement, GameRequirement.game_id == Game.id).distinct()

    games = (
        query.order_by(Game.title.asc())
        .offset(offset)
        .limit(limit)
        .all()
    )

    return [
        GameListItem(
            id=str(game.id),
            slug=game.slug,
            title=game.title,
            release_date=str(game.release_date) if game.release_date else None,
            metacritic_score=game.metacritic_score,
            cover_image_url=game.cover_image_url,
        )
        for game in games
    ]


@router.get("/{slug}", response_model=GameDetailOut)
def get_game(slug: str, db: Session = Depends(get_db)):
    game = (
        db.query(Game)
        .options(
            selectinload(Game.genres),
            selectinload(Game.platforms),
        )
        .filter(Game.slug == slug)
        .first()
    )

    if not game:
        raise HTTPException(status_code=404, detail="Game not found")

    images = db.query(Image).filter(Image.game_id == game.id).all()
    videos = db.query(Video).filter(Video.game_id == game.id).all()
    requirements = db.query(GameRequirement).filter(GameRequirement.game_id == game.id).all()

    return GameDetailOut(
        id=str(game.id),
        slug=game.slug,
        title=game.title,
        description=game.description,
        release_date=str(game.release_date) if game.release_date else None,
        metacritic_score=game.metacritic_score,
        cover_image_url=game.cover_image_url,
        background_image_url=game.background_image_url,
        average_playtime=game.average_playtime,
        genres=[
            GenreOut(id=g.id, name=g.name, slug=g.slug)
            for g in game.genres
        ],
        platforms=[
            PlatformOut(id=p.id, name=p.name)
            for p in game.platforms
        ],
        images=[
            ImageOut(id=str(i.id), url=i.url, image_type=i.image_type)
            for i in images
        ],
        videos=[
            VideoOut(id=str(v.id), url=v.url, video_type=v.video_type)
            for v in videos
        ],
        requirements=[
            RequirementOut(
                id=str(r.id),
                requirement_type=r.requirement_type,
                raw_text=r.raw_text,
            )
            for r in requirements
        ],
    )