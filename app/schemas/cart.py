from pydantic import BaseModel
from typing import Optional
from .product import Product, ProductVariant

class CartItemBase(BaseModel):
    product_id: int
    variant_id: int
    quantity: int = 1

class CartItemCreate(CartItemBase):
    pass

class CartItemUpdate(BaseModel):
    quantity: int

class CartItem(CartItemBase):
    id: int
    user_id: int
    product: Optional[Product] = None
    variant: Optional[ProductVariant] = None
    
    class Config:
        from_attributes = True
        