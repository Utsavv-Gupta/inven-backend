from pydantic import BaseModel
from app.schemas.category import CategoryResponse

class ProductCreate(BaseModel):
    name: str
    category_id: int

class ProductResponse(BaseModel):
    id: int
    name: str
    category: CategoryResponse

    class Config:
        from_attributes = True