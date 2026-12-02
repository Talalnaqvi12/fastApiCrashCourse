




# we have a model class here 
#to map this class with the database we need to create the alchemy class so that the mapping can be completed
#so that we can use the ORM



from pydantic import BaseModel , ConfigDict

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


    model_config = ConfigDict(from_attributes=True)   