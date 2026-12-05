from datetime import datetime
from decimal import Decimal
from typing import Optional
from pydantic import BaseModel, ConfigDict, Field


class PantryItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=120)
    quantity_oz: Decimal = Field(..., gt=0, max_digits=10, decimal_places=2)
    category: str = Field(default="Pantry", max_length=60)
    expires_at: Optional[datetime] = None


class PantryItemResponse(PantryItemCreate):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

class PantryItemUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=120)
    quantity_oz: Optional[Decimal] = Field(
        default=None, gt=0, max_digits=10, decimal_places=2
    )
    category: Optional[str] = Field(default=None, max_length=60)
    expires_at: Optional[datetime] = None