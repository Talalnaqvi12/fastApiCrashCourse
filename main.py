
# from fastapi import Depends, FastAPI, HTTPException
# from sqlalchemy.orm import Session

# from database import Base, engine, get_db
# from database_models import ProductDB
# from models import ProductCreate, Products

# Base.metadata.create_all(bind=engine)
# app=FastAPI()



# # A standard Python list (array) of product data
# products_list = [
#     {
#         "id": 1,
#         "name": "Wireless Mouse",
#         "price": 29.99,
#         "description": "Ergonomic wireless mouse with USB receiver",
#         "quantity": 150
#     },
#     {
#         "id": 2,
#         "name": "Mechanical Keyboard",
#         "price": 89.99,
#         "description": "RGB backlit mechanical keyboard with blue switches",
#         "quantity": 75
#     },
#     {
#         "id": 3,
#         "name": "USB-C Hub",
#         "price": 19.99,
#         "description": "7-in-1 USB-C adapter with 4K HDMI and power delivery",
#         "quantity": 200
#     }
# ]




# # in real world when we use get and post requiest we are using the same table of products 

# # @app.get("/products")
# # def all_products():
# #     return products_list


# #we added the productCreate Model which is responsible for creation of product inside the add_product function
# # then we append the product the new data inside same list and then return the updated product array
# #@app.post("/products")
# #def add_products(product:ProductCreate):
#  #   products_list.append(product)
#   #  return product


# #fetch by id 
# #the function is taking id as an argument when we pass the id inside the function
# # we then loop through the array to find the product and applied the condtion if product.id is present simply return the product
# # @app.get("/product/{id}")
# # def product_by_id(id:int):
# #     for product in products_list: 
# #         if product["id"] == id:
# #           return product







# @app.get("/products")
# def all_products():
#     return products_list


# @app.post("/products", response_model=Products, status_code=201)
# def add_products(product: ProductCreate, db: Session = Depends(get_db)):
#     db_product = ProductDB(**product.model_dump())
#     db.add(db_product)
#     db.commit()
#     db.refresh(db_product)
#     return db_product


# @app.get("/product/{id}", response_model=Products)
# def product_by_id(id: int, db: Session = Depends(get_db)):
#     product = db.query(ProductDB).filter(ProductDB.id == id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     return product













from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from database import Base, SessionLocal, engine, get_db
from database_models import ProductDB
from models import ProductCreate, Products

Base.metadata.create_all(bind=engine)

app = FastAPI()

products_list = [
    {
        "id": 1,
        "name": "Wireless Mouse",
        "price": 29.99,
        "description": "Ergonomic wireless mouse with USB receiver",
        "quantity": 150,
    },
    {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 89.99,
        "description": "RGB backlit mechanical keyboard with blue switches",
        "quantity": 75,
    },
    {
        "id": 3,
        "name": "USB-C Hub",
        "price": 19.99,
        "description": "7-in-1 USB-C adapter with 4K HDMI and power delivery",
        "quantity": 200,
    },
]

# Seed initial rows into PostgreSQL only when the products table is empty
db = SessionLocal()
try:
    if db.query(ProductDB).count() == 0:
        for item in products_list:
            db.add(ProductDB(**{k: v for k, v in item.items() if k != "id"}))
        db.commit()
finally:
    db.close()


@app.get("/products")
def all_products():
    return products_list


@app.post("/products", response_model=Products, status_code=201)
def add_products(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = ProductDB(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@app.get("/product/{id}", response_model=Products)
def product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product