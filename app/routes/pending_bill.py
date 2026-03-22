from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.pending_bill import PendingBill, PendingBillItem
from app.models.variant import Variant
from app.models.sale import Sale, SaleItem
from app.schemas.pending_bill import PendingBillCreate, PendingBillResponse
from typing import List

router = APIRouter()

@router.post("/pending-bills", response_model=PendingBillResponse)
def create_pending_bill(bill: PendingBillCreate, db: Session = Depends(get_db)):
    for item in bill.items:
        variant = db.query(Variant).filter(Variant.id == item.variant_id).first()
        if not variant:
            raise HTTPException(status_code=404, detail=f"Variant {item.variant_id} not found")
        if variant.stock_count < item.quantity:
            raise HTTPException(status_code=400, detail=f"Insufficient stock for variant {item.variant_id}")
    new_bill = PendingBill(status="waiting")
    db.add(new_bill)
    db.flush()
    for item in bill.items:
        bill_item = PendingBillItem(
            pending_bill_id=new_bill.id,
            variant_id=item.variant_id,
            quantity=item.quantity
        )
        db.add(bill_item)
    db.commit()
    db.refresh(new_bill)
    return new_bill

@router.get("/pending-bills", response_model=List[PendingBillResponse])
def get_pending_bills(db: Session = Depends(get_db)):
    return db.query(PendingBill).filter(PendingBill.status == "waiting").all()

@router.post("/pending-bills/{bill_id}/approve", response_model=dict)
def approve_pending_bill(bill_id: int, db: Session = Depends(get_db)):
    bill = db.query(PendingBill).filter(PendingBill.id == bill_id).first()
    if not bill:
        raise HTTPException(status_code=404, detail="Pending bill not found")
    if bill.status != "waiting":
        raise HTTPException(status_code=400, detail="Bill is not in waiting state")
    new_sale = Sale()
    db.add(new_sale)
    db.flush()
    low_stock_alerts = []
    for item in bill.items:
        variant = item.variant
        variant.stock_count -= item.quantity
        if variant.stock_count < variant.low_stock_threshold:
            low_stock_alerts.append({
                "variant_id": variant.id,
                "product_name": variant.brand.product.name,
                "brand_name": variant.brand.name,
                "size_label": variant.size_label,
                "current_stock": variant.stock_count
            })
        sale_item = SaleItem(
            sale_id=new_sale.id,
            variant_id=item.variant_id,
            quantity=item.quantity,
            selling_price=variant.selling_price,
            purchase_price=variant.purchase_price
        )
        db.add(sale_item)
    bill.status = "approved"
    db.commit()
    return {
        "message": "Bill approved",
        "sale_id": new_sale.id,
        "low_stock_alerts": low_stock_alerts
    }