








from pydantic import BaseModel

class ProductCreate(BaseModel):
    # ✅ Correctly indented
    name: str
    price: float
    description: str
    quantity: int



     # when we create the model class for data validation and pass the BASEMODEL inside model class we dont need to create the constructor it will autmatically create the constructor for us

# # no need to send the id when sending a post request


class Products(BaseModel):
    # ✅ Correctly indented
    id: int
    name: str
    price: float
    description: str
    quantity: int