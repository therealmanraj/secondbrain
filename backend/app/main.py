from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from app.core.config import settings
from app.core.db import SessionDep
from app.notes.router import router as notes_router

app = FastAPI(title="secondbrain")

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(notes_router)


@app.get("/health")
def health(db: SessionDep):
    db.execute(text("SELECT 1"))
    return {"status": "ok", "database": "ok"}
