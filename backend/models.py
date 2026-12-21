
from pydantic import BaseModel

class Product(BaseModel):
    id : int
    name : str
    disc: str
    price : float
    quantity : int


    # def __init__(self, id : int ,name :str, disc:str,price:float,quantity:int):
    #     self.id = id
    #     self.name = name
    #     self.disc = disc
    #     self.price = price
    #     self.quantity = quantity
        

