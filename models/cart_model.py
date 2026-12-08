from pydantic import BaseModel

class CartModel(BaseModel):
    id:int
    userId:int
    totalProducts: int
    totalQuantity: int