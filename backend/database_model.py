from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column , String , Integer,Float

base = declarative_base()

class Product(base):

    __tablename__ = "product"

    id = Column(Integer, primary_key= True) # type: ignore
    name = Column(String(100))
    disc = Column(String(100))
    price = Column(Float)
    quantity = Column(Integer)

