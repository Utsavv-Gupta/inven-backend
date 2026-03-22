from fastapi import FastAPI
from app.database import engine, Base
from app.routes import category, product, brand, variant, order, pending_bill, report

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(category.router)
app.include_router(product.router)
app.include_router(brand.router)
app.include_router(variant.router)
app.include_router(order.router)
app.include_router(pending_bill.router)
app.include_router(report.router)

@app.get("/")
def read_root():
    return {"message": "Inven API is running"}