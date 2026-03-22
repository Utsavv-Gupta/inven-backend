from pydantic import BaseModel
from app.schemas.product import ProductResponse

class BrandCreate(BaseModel):
    name: str
    product_id: int

class BrandResponse(BaseModel):
    id: int
    name: str
    product: ProductResponse

    class Config:
        from_attributes = True