from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.reference import Genre, Platform
from app.schemas.game import GenreOut, PlatformOut

router = APIRouter(tags=["Metadata"])


@router.get("/genres", response_model=list[GenreOut])
def list_genres(db: Session = Depends(get_db)):
    genres = db.query(Genre).order_by(Genre.name.asc()).all()
    return [GenreOut(id=g.id, name=g.name, slug=g.slug) for g in genres]


@router.get("/platforms", response_model=list[PlatformOut])
def list_platforms(db: Session = Depends(get_db)):
    platforms = db.query(Platform).order_by(Platform.name.asc()).all()
    return [PlatformOut(id=p.id, name=p.name) for p in platforms]