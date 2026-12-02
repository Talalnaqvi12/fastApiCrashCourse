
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













from fastapi import Depends, FastAPI, HTTPException, status,Response
from sqlalchemy.orm import Session
from sqlalchemy import select
from database import Base, SessionLocal, engine, get_db
from database_models import ProductDB
from models import ProductCreate, Products




#checks fastapi_db and creates the products table if it does not exist yet.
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


# @app.get("/products")
# def all_products():
#     return products_list


@app.post("/products", response_model=Products, status_code=201)
def add_products(product: ProductCreate, db: Session = Depends(get_db)):

    #ProductDB receives each keyword argument (name, price, description, quantity) and assigns it to the matching column attribute on the new ProductDB row object (db_product).
    #the keyword argument names (name, price, description, quantity) come from the fields defined on ProductCreate in models.py.
    #thats how the mapping between application and db is done takes key args from models.py and mapped them with the ProductDB keys
        #unpacks the validated data from the models.py using 
        #product.model_dump() turns the validated data into a dictionary, ** unpacks it into keyword arguments,
#and ProductDB also build an in row memory object
#Before db.commit(): db_product = ProductDB(**product.model_dump()) creates a Python object in RAM with attributes like db_product.name, db_product.price, db_product.description, and db_product.quantity. At this point, it exists only in your Python process—not yet as a committed row in PostgreSQL.
    db_product = ProductDB(**product.model_dump())
    #puts the object into the session so SQLAlchemy tracks it.
    db.add(db_product)
    #) sends the SQL INSERT to PostgreSQL and permanently saves the row.
    db.commit()
    db.refresh(db_product)
    return db_product




#get by id 
@app.get("/product/{id}", response_model=Products)
def product_by_id(id: int, db: Session = Depends(get_db)):
    product = db.query(ProductDB).filter(ProductDB.id == id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product








    

@app.get("/products", response_model=list[Products])
def get_all_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    products = db.query(ProductDB).offset(skip).limit(limit).all()
    return products








#Create and Read Function Working
# Corrected Step-by-Step Flow for POST /products
# Database setup (database.py & main.py): engine and SessionLocal are created in database.py, and Base.metadata.create_all(bind=engine) ensures the products table exists in PostgreSQL.

# Request arrives at FastAPI (models.py): A client sends JSON to POST /products. FastAPI parses and validates that JSON against ProductCreate in models.py. If validation fails, FastAPI stops and returns 422 without calling your function.

# Route runs with a DB session (main.py & database.py): Once valid, FastAPI calls add_products in main.py and injects a database session (db) from get_db() in database.py.

# Convert to ORM row (database_models.py): main.py unpacks the validated data (**product.model_dump()) into ProductDB(...) from database_models.py to create a row object for the products table.

# Save to PostgreSQL (main.py -> database.py -> PostgreSQL): db.add(db_product) stages the row, db.commit() writes it to PostgreSQL through the session's engine connection, db.refresh(db_product) loads the generated id, and get_db() closes the session when the request finishes.












# delete by id 
@app.delete("/items/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    result =  db.execute(select(ProductDB).where(ProductDB.id == item_id))
    print(result)
    item = result.scalar_one_or_none()
    
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, 
            detail=f"Item with id {item_id} not found"
        )
    
    db.delete(item) # Note: In SQLAlchemy 2.0, async delete IS awaited
    db.commit()
    
    #return Response(status_code=status.HTTP_204_NO_CONTENT)
    return {"message": f"Product with id {item_id} deleted"}
#updated main.py

# did some other changes in main branch by some other dev and i will pull this main before merging 
# my branch into main 