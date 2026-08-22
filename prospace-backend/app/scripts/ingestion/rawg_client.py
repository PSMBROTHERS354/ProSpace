import time

import httpx

from app.core.config import settings


class RawgClient:
    def __init__(self, api_key: str = None, base_url: str = None, rate_limit_per_min: int = 30):
        self.api_key = api_key or settings.RAWG_API_KEY
        self.base_url = base_url or settings.RAWG_BASE_URL
        self.client = httpx.Client(
            timeout=httpx.Timeout(20.0, connect=30.0),
            limits=httpx.Limits(max_keepalive_connections=5, max_connections=10),
        )
        self.rate_limit_per_min = rate_limit_per_min
        self._last_call = 0.0
        self._min_interval = 60.0 / max(1, rate_limit_per_min)

        if not self.api_key:
            raise ValueError("RAWG_API_KEY is missing")

    def _throttle(self):
        elapsed = time.time() - self._last_call
        if elapsed < self._min_interval:
            time.sleep(self._min_interval - elapsed)
        self._last_call = time.time()

    def list_games(self, page: int = 1, page_size: int = 40, ordering: str = "-added"):
        self._throttle()
        params = {
            "key": self.api_key,
            "page": page,
            "page_size": page_size,
            "ordering": ordering,
        }
        resp = self.client.get(f"{self.base_url}/games", params=params)
        resp.raise_for_status()
        return resp.json()

    def get_game(self, rawg_id: int):
        self._throttle()
        params = {"key": self.api_key}
        resp = self.client.get(f"{self.base_url}/games/{rawg_id}", params=params)
        resp.raise_for_status()
        return resp.json()

    def get_game_screenshots(self, rawg_id: int):
        self._throttle()
        params = {"key": self.api_key}
        resp = self.client.get(f"{self.base_url}/games/{rawg_id}/screenshots", params=params)
        resp.raise_for_status()
        return resp.json()

    def get_game_movies(self, rawg_id: int):
        self._throttle()
        params = {"key": self.api_key}
        resp = self.client.get(f"{self.base_url}/games/{rawg_id}/movies", params=params)
        resp.raise_for_status()
        return resp.json()