from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from database import SessionLocal
from models import Customer
from database import engine
from models import Base


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # OK for test
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def startup():
    Base.metadata.create_all(bind=engine)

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
    limit: int = Query(10, le=100)
):
    db: Session = SessionLocal()

    offset = (page - 1) * limit

    customers = db.query(Customer).offset(offset).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "data": customers
    }