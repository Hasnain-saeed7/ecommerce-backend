from pydantic import BaseModel, EmailStr
from datetime import datetime
from typing import Optional, List
from app.models.order import OrderStatus

class OrderItemBase(BaseModel):
    product_id: int
    variant_id: int
    product_name: str
    size: str
    color: str
    quantity: int
    price: float

class OrderItemCreate(OrderItemBase):
    pass

class OrderItemSchema(OrderItemBase):
    id: int
    order_id: int
    
    class Config:
        from_attributes = True

class OrderBase(BaseModel):
    shipping_name: str
    shipping_email: EmailStr
    shipping_phone: str
    shipping_address: str
    shipping_city: str
    shipping_state: str
    shipping_zipcode: str
    shipping_country: str
    payment_method: str
    notes: Optional[str] = None

class OrderCreate(OrderBase):
    items: List[OrderItemCreate]

class OrderSchema(OrderBase):
    id: int
    order_number: str
    user_id: int
    subtotal: float
    shipping_cost: float
    tax: float
    total_amount: float
    status: OrderStatus
    payment_status: str
    tracking_number: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    order_items: List[OrderItemSchema] = []
    
    class Config:
        from_attributes = True