from pydantic import BaseModel
from typing import List
from app.schemas.variant import VariantResponse
from datetime import datetime

class OrderItemCreate(BaseModel):
    variant_id: int
    quantity: int

class OrderItemResponse(BaseModel):
    id: int
    variant_id: int
    quantity: int
    variant: VariantResponse

    class Config:
        from_attributes = True

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]

class OrderResponse(BaseModel):
    id: int
    status: str
    created_at: datetime
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True