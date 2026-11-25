
from pydantic import BaseModel, ConfigDict
from sqlalchemy import Column, Float, Integer, String
from database import Base


# 1. SQLAlchemy ORM table model (maps to the "products" table in PostgreSQL)
class ProductDB(Base):
    __tablename__ = "products"
# we have to create the db from page view admin or through cli the sql alchemy doesnt create the db automatically 

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    description = Column(String, nullable=False)
    quantity = Column(Integer, nullable=False)


