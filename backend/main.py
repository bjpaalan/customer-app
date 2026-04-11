from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import or_
from database import SessionLocal, engine
from models import Customer, Base
from import_csv import import_csv
import os


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    db_exists = os.path.exists("customers.db")

    Base.metadata.create_all(bind=engine)

    db = SessionLocal()
    count = db.query(Customer).count()
    db.close()

    if not db_exists or count == 0:
        import_csv()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def root():
    return {"message": "API is running"}

@app.get("/customers")
def get_customers(
    page: int = Query(1, ge=1),
    limit: int = Query(10, le=100),
    search: str = Query(None)
):
    db: Session = SessionLocal()

    query = db.query(Customer)

    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            or_(
                Customer.first_name.ilike(search_filter),
                Customer.last_name.ilike(search_filter),
                Customer.email.ilike(search_filter),
                Customer.ip_address.ilike(search_filter),
                Customer.company.ilike(search_filter),
                Customer.city.ilike(search_filter),
                Customer.title.ilike(search_filter),
                Customer.website.ilike(search_filter),
            )
        )

    total = query.count()

    customers = query.offset((page - 1) * limit).limit(limit).all()

    db.close()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": customers
    }