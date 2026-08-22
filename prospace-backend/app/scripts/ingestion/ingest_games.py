from sqlalchemy.exc import IntegrityError

from app.database.session import SessionLocal
from app.scripts.ingestion.rawg_client import RawgClient
from app.scripts.ingestion.rawg_sync import (
    sync_basic_game,
    sync_game_detail,
    sync_game_media,
    sync_game_requirements,
)


def sync_top_n(page_limit=1, per_page=5, with_details=True):
    client = RawgClient()
    db = SessionLocal()
    try:
        for page in range(1, page_limit + 1):
            data = client.list_games(page=page, page_size=per_page)
            for g in data.get("results", []):
                game = sync_basic_game(db, g)

                if with_details and game.rawg_id:
                    detail = client.get_game(game.rawg_id)
                    sync_game_detail(db, game, detail)

                    screenshots = client.get_game_screenshots(game.rawg_id)
                    movies = client.get_game_movies(game.rawg_id)

                    sync_game_requirements(db, game, detail)
                    sync_game_media(db, game, screenshots, movies)

                try:
                    db.commit()
                    print(f"Synced: {game.title}")
                except IntegrityError:
                    db.rollback()
                    print(f"Skipped/rolled back: {game.title}")
    finally:
        db.close()


if __name__ == "__main__":
    sync_top_n(page_limit=1, per_page=5, with_details=True)