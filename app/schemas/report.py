from pydantic import BaseModel
from typing import List
from datetime import datetime

class ReportItem(BaseModel):
    variant_id: int
    product_name: str
    brand_name: str
    size_label: str
    quantity_sold: int
    selling_price: float
    purchase_price: float
    revenue: float
    profit: float

    class Config:
        from_attributes = True

class SalesReport(BaseModel):
    from_date: datetime
    to_date: datetime
    items: List[ReportItem]
    total_revenue: float
    total_profit: float