from sqlalchemy import Column, Integer, String, Text
from database import Base

class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    last_name = Column(String, nullable=True)
    email = Column(String)
    gender = Column(String, nullable=True)
    ip_address = Column(String, nullable=True)
    company = Column(String, nullable=True)
    city = Column(String, nullable=True)
    title = Column(String, nullable=True)
    website = Column(Text, nullable=True)