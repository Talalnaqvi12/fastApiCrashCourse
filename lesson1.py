# the fast api is the fastest way to create the api and fast api is widely used
# the fast api works together with many things and uvicorn is one 
# uvicorn is basically a web server implementation used to run python


# when we run the command uvicorn main:app --reload 
# so main is the file name  and app is basically the FASTAPI server object app=FASTAPI()

# Whenever we develop and application in the fast api one thing that is a industry standard which is 
#pandentic,pydantic is a data validation library as we know that inside python the data types are
# not defined as good as it should be so this shortcoming is solved by the pydentic 
# we will build a small web application in this crash course using pydentic, uvicorn and fast api
# we create the virtual environement evert time we build the web app and inastall all the dependencies 
# and packages inside that environment we install virtual environment because if we want to take
# the application in to the prod we can take it easily cuz all the dependencies are installed in it


# whenever we install the dependencies or libraries in python its a good practice to run  pip freeze > requirements.txt 
# so that all the libraries and everthing that is installed in our package will appear inside the 
# requirements.txt this will make it easy to install the repo on anydevice




from FASTAPI import FASTAPI
from pydentic import BASEMODEL


app=FASTAPI()


# the pydentic base model is used to validate the data basically whenever we create fast api we either 
# basically a base model in pydentic is used to validate the data like whenever we send or receive the data using fast api basemodel helps us to define the datatype of each model
# for example if we are working on a post request of ecomm app we send the product title which is string so that the data should not get broke 







# we will mostly create two types of model one for sending the data one for receving the data
# and whenever i talk about data i am talking about web request
#and we create the model for the types of data in pydentic like if we are receiving the request
#  we will create a separate model to receive the data for example and to send the data 


# from datetime import datetime
# from fastapi import Depends, FastAPI, status
# from pydantic import BaseModel, Field
# from sqlmodel import Field, Session, SQLModel, create_engine

# app = FastAPI()

# ==========================================
# 1. THE REQUEST MODEL (What the client sends)
# ==========================================
# Notice: No ID, no timestamps. Only fields the user is allowed to input.
# class ProductCreate(BaseModel):
#   title: str = Field(..., min_length=2, max_length=100)
#   price: float = Field(..., gt=0, description="Price must be greater than zero")
#   stock: int = Field(default=0, ge=0)
#   category: str = "general"


# ==========================================
# 2. THE DATABASE MODEL (What lives in PostgreSQL)
# ==========================================
# Notice: Includes the primary key ID and auto-generated fields.
# class Product(SQLModel, table=True):
#   __tablename__ = "products"

#   id: int | None = Field(default=None, primary_key=True)
#   title: str
#   price: float
#   stock: int
#   category: str
#   created_at: datetime = Field(default_factory=datetime.now)


# ==========================================
# 3. THE ENDPOINT
# ==========================================
# @app.post("/api/products", status_code=status.HTTP_201_CREATED)
# def create_product(product_in: ProductCreate, session: Session = Depends()):
  # Pydantic validates 'product_in' automatically before this line runs.
  # Now we map the validated input data into our database model instance.
  
#   db_product = Product(
#       title=product_in.title,
#       price=product_in.price,
#       stock=product_in.stock,
#       category=product_in.category,
#       # id and created_at are handled automatically by the system
#   )

#   session.add(db_product)
#   session.commit()
#   session.refresh(db_product)  # Refresh to get the generated ID and timestamp

#   return {
#       "status": "success",
#       "message": "Product created successfully",
#       "product": db_product,
#   }



# these models are basically similar to the mern
#  model like they are responsible for defining the data types of each varaible













# 1. What is a Decorator?
# In Python, a decorator is a design pattern used to modify or extend the behavior of a function without changing its actual code. You spot them by the @ symbol placed right above a function definition.

# Think of a decorator like a security guard or a wrapper around your function:

# It intercepts the call to your function.

# It can run code before or after your function executes.

# In FastAPI, decorators are how you connect a standard Python function to a web route and HTTP method.

# 1. The Decorator (Defines the HTTP method and URL path)
# @app.get("/api/products/{product_id}", status_code=status.HTTP_200_OK)
# def get_product(
#     product_id: int,  # 2. Path or Query Parameters (automatically parsed & validated)
#     session: Session = Depends(
#         get_session
#     ),  # 3. Dependency Injection (e.g., Database Session)
# ):
# # 4. Business Logic & Database Querying
#   product = session.get(Product, product_id)

#   if not product:
#     # 5. Exception Handling
#     raise HTTPException(
#         status_code=status.HTTP_404_NOT_FOUND, detail="Product not found"
#     )

#   # 6. Return Data (FastAPI automatically serializes this dict/model into JSON)
#   return {"status": "success", "data": product}