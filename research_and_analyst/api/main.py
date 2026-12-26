from contextlib import asynccontextmanager
from fastapi import FastAPI

from pathlib import Path
from fastapi.staticfiles import StaticFiles

from research_and_analyst.api.routes.v1 import router
from research_and_analyst.database.db import Base, engine
from research_and_analyst.database import models
from research_and_analyst.workers.tasks import BackgroundResearch
from fastapi.middleware.cors import CORSMiddleware
from research_and_analyst.api.routes.auth import (
    router as auth_router
)
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from research_and_analyst.api.rate_limiter import limiter
from prometheus_fastapi_instrumentator import Instrumentator

worker = BackgroundResearch()

@asynccontextmanager
async def lifespan(app: FastAPI):

    # Application startup
    Base.metadata.create_all(bind=engine)
    worker.start()
    app.state.worker = worker


    yield

    # Application shutdown
    worker.stop()


app = FastAPI(
    title="Research Report Generator",
    lifespan=lifespan
)

Instrumentator().instrument(app).expose(app)

app.state.limiter = limiter

app.add_exception_handler(
    RateLimitExceeded,
    _rate_limit_exceeded_handler
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router)


@app.get("/health")
def health():
    return {"status": "ok"}

app.include_router(auth_router)

BASE_DIR = Path(__file__).resolve().parents[2]
FRONTEND_DIR = BASE_DIR / "frontend" / "dist"

if FRONTEND_DIR.is_dir():
    app.mount(
        "/",
        StaticFiles(directory=FRONTEND_DIR, html=True),
        name="frontend"
    )