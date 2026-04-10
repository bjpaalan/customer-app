import csv
from database import SessionLocal, engine
from models import Base, Customer

Base.metadata.create_all(bind=engine)

db = SessionLocal()

with open("../data/customers.csv", newline='', encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile)

    for row in reader:
        customer = Customer(
            first_name=row.get("first_name"),
            email=row.get("email"),
        )
        db.add(customer)

db.commit()
db.close()

print("CSV imported successfully!")