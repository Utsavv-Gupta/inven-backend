from pydantic import BaseModel
from typing import Optional
from app.schemas.brand import BrandResponse

class VariantCreate(BaseModel):
    size_label: str
    selling_price: float
    purchase_price: float
    low_stock_threshold: int
    brand_id: int

class VariantResponse(BaseModel):
    id: int
    size_label: str
    selling_price: float
    purchase_price: float
    stock_count: int
    low_stock_threshold: int
    qr_code: Optional[str]
    brand: BrandResponse

    class Config:
        from_attributes = True