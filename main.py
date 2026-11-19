
# from fastapi import FASTAPI
from fastapi import FastAPI  # ✅ Correct
from models import Products
from models import ProductCreate


app=FastAPI()



# A standard Python list (array) of product data
products_list = [
    {
        "id": 1,
        "name": "Wireless Mouse",
        "price": 29.99,
        "description": "Ergonomic wireless mouse with USB receiver",
        "quantity": 150
    },
    {
        "id": 2,
        "name": "Mechanical Keyboard",
        "price": 89.99,
        "description": "RGB backlit mechanical keyboard with blue switches",
        "quantity": 75
    },
    {
        "id": 3,
        "name": "USB-C Hub",
        "price": 19.99,
        "description": "7-in-1 USB-C adapter with 4K HDMI and power delivery",
        "quantity": 200
    }
]




# in real world when we use get and post requiest we are using the same table of products 

@app.get("/products")
def all_products():
    return products_list


#we added the productCreate Model which is responsible for creation of product inside the add_product function
# then we append the product the new data inside same list and then return the updated product array
@app.post("/products")
def add_products(product:ProductCreate):
    products_list.append(product)
    return product


#fetch by id 
#the function is taking id as an argument when we pass the id inside the function
# we then loop through the array to find the product and applied the condtion if product.id is present simply return the product
@app.get("/product/{id}")
def product_by_id(id:int):
    for product in products_list: 
        if product["id"] == id:
          return product



