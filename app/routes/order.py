from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.order import Order, OrderItem
from app.models.variant import Variant
from app.schemas.order import OrderCreate, OrderResponse
from typing import List

router = APIRouter()

@router.post("/orders", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    new_order = Order(status="pending")
    db.add(new_order)
    db.flush()
    for item in order.items:
        variant = db.query(Variant).filter(Variant.id == item.variant_id).first()
        if not variant:
            raise HTTPException(status_code=404, detail=f"Variant {item.variant_id} not found")
        order_item = OrderItem(
            order_id=new_order.id,
            variant_id=item.variant_id,
            quantity=item.quantity
        )
        db.add(order_item)
    db.commit()
    db.refresh(new_order)
    return new_order

@router.get("/orders", response_model=List[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()

@router.patch("/orders/{order_id}/activate", response_model=OrderResponse)
def activate_order(order_id: int, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    if order.status == "active":
        raise HTTPException(status_code=400, detail="Order is already active")
    for item in order.items:
        item.variant.stock_count += item.quantity
    order.status = "active"
    db.commit()
    db.refresh(order)
    return order