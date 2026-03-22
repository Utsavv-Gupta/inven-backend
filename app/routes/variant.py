from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.variant import Variant
from app.models.brand import Brand
from app.schemas.variant import VariantCreate, VariantResponse
from typing import List
import uuid

router = APIRouter()

@router.post("/variants", response_model=VariantResponse)
def create_variant(variant: VariantCreate, db: Session = Depends(get_db)):
    brand = db.query(Brand).filter(Brand.id == variant.brand_id).first()
    if not brand:
        raise HTTPException(status_code=404, detail="Brand not found")
    qr = f"VARIANT-{uuid.uuid4().hex[:8].upper()}"
    new_variant = Variant(
        size_label=variant.size_label,
        selling_price=variant.selling_price,
        purchase_price=variant.purchase_price,
        low_stock_threshold=variant.low_stock_threshold,
        brand_id=variant.brand_id,
        qr_code=qr
    )
    db.add(new_variant)
    db.commit()
    db.refresh(new_variant)
    return new_variant

@router.get("/variants", response_model=List[VariantResponse])
def get_variants(db: Session = Depends(get_db)):
    return db.query(Variant).all()

@router.get("/variants/qr/{qr_code}", response_model=VariantResponse)
def get_variant_by_qr(qr_code: str, db: Session = Depends(get_db)):
    variant = db.query(Variant).filter(Variant.qr_code == qr_code).first()
    if not variant:
        raise HTTPException(status_code=404, detail="Variant not found")
    return variant