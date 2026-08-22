from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.auth import router as auth_router
from app.api.v1.games import router as games_router
from app.api.v1.meta import router as meta_router
from app.api.v1.compatibility import router as compatibility_router

app = FastAPI(title="ProSpace API", version="0.1.0")

origins = [
    "http://127.0.0.1:5173",
    "http://localhost:5173",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "ProSpace backend is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth_router)
app.include_router(games_router)
app.include_router(meta_router)
app.include_router(compatibility_router)