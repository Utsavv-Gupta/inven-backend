from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.brand import Brand
from app.models.product import Product
from app.schemas.brand import BrandCreate, BrandResponse
from typing import List

router = APIRouter()

@router.post("/brands", response_model=BrandResponse)
def create_brand(brand: BrandCreate, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == brand.product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    new_brand = Brand(name=brand.name, product_id=brand.product_id)
    db.add(new_brand)
    db.commit()
    db.refresh(new_brand)
    return new_brand

@router.get("/brands", response_model=List[BrandResponse])
def get_brands(db: Session = Depends(get_db)):
    return db.query(Brand).all()