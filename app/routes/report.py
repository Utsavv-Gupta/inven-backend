from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.sale import Sale, SaleItem
from app.models.variant import Variant
from app.models.brand import Brand
from app.models.product import Product
from app.schemas.report import SalesReport, ReportItem
from datetime import datetime

router = APIRouter()

@router.get("/reports/sales", response_model=SalesReport)
def get_sales_report(
    from_date: datetime,
    to_date: datetime,
    db: Session = Depends(get_db)
):
    sales = db.query(Sale).filter(
        Sale.created_at >= from_date,
        Sale.created_at <= to_date
    ).all()

    report_items = []
    total_revenue = 0.0
    total_profit = 0.0

    for sale in sales:
        for item in sale.items:
            variant = item.variant
            brand = variant.brand
            product = brand.product
            revenue = item.selling_price * item.quantity
            profit = (item.selling_price - item.purchase_price) * item.quantity
            total_revenue += revenue
            total_profit += profit
            report_items.append(ReportItem(
                variant_id=variant.id,
                product_name=product.name,
                brand_name=brand.name,
                size_label=variant.size_label,
                quantity_sold=item.quantity,
                selling_price=item.selling_price,
                purchase_price=item.purchase_price,
                revenue=revenue,
                profit=profit
            ))

    return SalesReport(
        from_date=from_date,
        to_date=to_date,
        items=report_items,
        total_revenue=total_revenue,
        total_profit=total_profit
    )