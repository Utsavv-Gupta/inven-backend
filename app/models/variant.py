from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Variant(Base):
    __tablename__ = "variants"

    id = Column(Integer, primary_key=True, index=True)
    size_label = Column(String, nullable=False)
    selling_price = Column(Float, nullable=False)
    purchase_price = Column(Float, nullable=False)
    stock_count = Column(Integer, default=0)
    low_stock_threshold = Column(Integer, nullable=False)
    qr_code = Column(String, unique=True, nullable=True)
    brand_id = Column(Integer, ForeignKey("brands.id"), nullable=False)

    brand = relationship("Brand", back_populates="variants")