from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class PendingBill(Base):
    __tablename__ = "pending_bills"

    id = Column(Integer, primary_key=True, index=True)
    status = Column(String, default="waiting")
    created_at = Column(DateTime, server_default=func.now())

    items = relationship("PendingBillItem", back_populates="pending_bill")


class PendingBillItem(Base):
    __tablename__ = "pending_bill_items"

    id = Column(Integer, primary_key=True, index=True)
    pending_bill_id = Column(Integer, ForeignKey("pending_bills.id"), nullable=False)
    variant_id = Column(Integer, ForeignKey("variants.id"), nullable=False)
    quantity = Column(Integer, nullable=False)

    pending_bill = relationship("PendingBill", back_populates="items")
    variant = relationship("Variant")