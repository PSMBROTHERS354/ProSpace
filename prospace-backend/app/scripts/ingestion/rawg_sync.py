from sqlalchemy.exc import IntegrityError
from app.models.requirements import GameRequirement
from app.models.game import Game
from app.models.reference import Genre, Platform, Developer, Publisher, Tag
from app.models.media import Image, Video


def upsert_reference(db, model, rawg_id, name, **extra):
    obj = db.query(model).filter(model.rawg_id == rawg_id).first()
    if obj:
        for k, v in extra.items():
            setattr(obj, k, v)
        if name and hasattr(obj, "name"):
            obj.name = name
        return obj

    obj = model(rawg_id=rawg_id, name=name, **extra)
    db.add(obj)
    db.flush()
    return obj


def sync_game_detail(db, game, detail):
    game.description = detail.get("description_raw") or detail.get("description")
    game.release_date = detail.get("released")
    game.metacritic_score = detail.get("metacritic")
    game.cover_image_url = detail.get("background_image")
    game.background_image_url = detail.get("background_image")
    game.average_playtime = detail.get("playtime")

    genres = []
    for item in detail.get("genres", []):
        genres.append(upsert_reference(db, Genre, item.get("id"), item.get("name"), slug=item.get("slug")))

    platforms = []
    for p in detail.get("platforms", []):
        platform = p.get("platform") or p
        platforms.append(upsert_reference(db, Platform, platform.get("id"), platform.get("name")))

    developers = []
    for item in detail.get("developers", []):
        developers.append(upsert_reference(db, Developer, item.get("id"), item.get("name")))

    publishers = []
    for item in detail.get("publishers", []):
        publishers.append(upsert_reference(db, Publisher, item.get("id"), item.get("name")))

    tags = []
    for item in detail.get("tags", []):
        tags.append(upsert_reference(db, Tag, item.get("id"), item.get("name")))

    game.genres = genres
    game.platforms = platforms
    game.developers = developers
    game.publishers = publishers
    game.tags = tags

    db.flush()


def sync_basic_game(db, g):
    rawg_id = g.get("id")
    title = g.get("name")
    slug = g.get("slug") or f"{title}-{rawg_id}"
    exist = db.query(Game).filter(Game.rawg_id == rawg_id).first()
    if exist:
        return exist
    game = Game(rawg_id=rawg_id, title=title, slug=slug)
    db.add(game)
    db.flush()
    return game
def sync_game_requirements(db, game, detail):
    db.query(GameRequirement).filter(GameRequirement.game_id == game.id).delete()

    for platform_block in detail.get("platforms", []):
        reqs = platform_block.get("requirements_en") or platform_block.get("requirements")
        if not reqs:
            continue

        minimum = reqs.get("minimum")
        recommended = reqs.get("recommended")

        if minimum:
            db.add(
                GameRequirement(
                    game_id=game.id,
                    requirement_type="minimum",
                    raw_text=minimum,
                )
            )

        if recommended:
            db.add(
                GameRequirement(
                    game_id=game.id,
                    requirement_type="recommended",
                    raw_text=recommended,
                )
            )

    db.flush()


def sync_game_media(db, game, screenshots_data, movies_data):
    db.query(Image).filter(Image.game_id == game.id).delete()
    db.query(Video).filter(Video.game_id == game.id).delete()

    for shot in screenshots_data.get("results", []):
        url = shot.get("image")
        if url:
            db.add(
                Image(
                    game_id=game.id,
                    url=url,
                    image_type="screenshot",
                )
            )

    for movie in movies_data.get("results", []):
        data = movie.get("data") or {}
        url = data.get("max") or data.get("480")
        if url:
            db.add(
                Video(
                    game_id=game.id,
                    url=url,
                    video_type="trailer",
                )
            )

    db.flush()