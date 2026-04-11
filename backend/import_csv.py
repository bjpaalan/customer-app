def import_csv():
    import csv
    from database import SessionLocal
    from models import Customer

    db = SessionLocal()

    with open("../data/customers.csv", newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            customer = Customer(
                first_name=row.get("first_name"),
                last_name=row.get("last_name"),
                email=row.get("email"),
                gender=row.get("gender"),
                ip_address=row.get("ip_address"),
                company=row.get("company"),
                city=row.get("city"),
                title=row.get("title"),
                website=row.get("website"),
            )
            db.add(customer)

    db.commit()
    db.close()

    print("CSV imported successfully!")

if __name__ == "__main__":
    import_csv()