from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text

from database import engine, Base, get_db
import models  # noqa: F401
import schemas 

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


@app.post(
    "/pantry",
    response_model=schemas.PantryItemResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_pantry_item(item: schemas.PantryItemCreate, db: Session = Depends(get_db)):
    db_item = models.PantryItem(**item.model_dump())
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item


@app.get("/pantry", response_model=list[schemas.PantryItemResponse])
def list_pantry_items(db: Session = Depends(get_db)):
    return db.query(models.PantryItem).order_by(models.PantryItem.id).all()


@app.get("/pantry/{item_id}", response_model=schemas.PantryItemResponse)
def get_pantry_item(item_id: int, db: Session = Depends(get_db)):
    db_item = (
        db.query(models.PantryItem)
        .filter(models.PantryItem.id == item_id)
        .first()
    )
    if not db_item:
        raise HTTPException(status_code=404, detail="Pantry item not found")
    return db_item

@app.patch("/pantry/{item_id}", response_model=schemas.PantryItemResponse)
def update_pantry_item(
    item_id: int,
    item: schemas.PantryItemUpdate,
    db: Session = Depends(get_db),
):
    db_item = (
        db.query(models.PantryItem)
        .filter(models.PantryItem.id == item_id)
        .first()
    )
    if not db_item:
        raise HTTPException(status_code=404, detail="Pantry item not found")

    for field, value in item.model_dump(exclude_unset=True).items():
        setattr(db_item, field, value)

    db.commit()
    db.refresh(db_item)
    return db_item


@app.delete("/pantry/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_pantry_item(item_id: int, db: Session = Depends(get_db)):
    db_item = (
        db.query(models.PantryItem)
        .filter(models.PantryItem.id == item_id)
        .first()
    )
    if not db_item:
        raise HTTPException(status_code=404, detail="Pantry item not found")

    db.delete(db_item)
    db.commit()
    return None