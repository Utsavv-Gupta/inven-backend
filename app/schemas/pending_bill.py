from pydantic import BaseModel
from typing import List
from app.schemas.variant import VariantResponse
from datetime import datetime

class PendingBillItemCreate(BaseModel):
    variant_id: int
    quantity: int

class PendingBillItemResponse(BaseModel):
    id: int
    variant_id: int
    quantity: int
    variant: VariantResponse

    class Config:
        from_attributes = True

class PendingBillCreate(BaseModel):
    items: List[PendingBillItemCreate]

class PendingBillResponse(BaseModel):
    id: int
    status: str
    created_at: datetime
    items: List[PendingBillItemResponse]

    class Config:
        from_attributes = True