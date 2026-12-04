from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import engine, Base, get_db
import models  # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AlcheMise AI API",
    description="Backend API for AlcheMise AI pantry inventory and culinary math.",
    version="0.1.0",
)


@app.get("/health")
def line_check(db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))
    return {
        "status": "ok",
        "service": "alchemise-api",
        "station": "hot and ready",
        "database": "connected",
    }