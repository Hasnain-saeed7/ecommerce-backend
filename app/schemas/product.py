from pydantic import BaseModel
from datetime import datetime
from typing import Optional, List

# Category Schemas
class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None
    image_url: Optional[str] = None

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int
    
    class Config:
        from_attributes = True

# Product Variant Schemas
class ProductVariantBase(BaseModel):
    size: str
    color: str
    color_code: Optional[str] = None
    stock: int = 0
    sku: Optional[str] = None

class ProductVariantCreate(ProductVariantBase):
    pass

class ProductVariant(ProductVariantBase):
    id: int
    product_id: int
    
    class Config:
        from_attributes = True

# Product Schemas
class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    discount_price: Optional[float] = None
    brand: Optional[str] = None
    material: Optional[str] = None
    gender: Optional[str] = None
    subcategory: Optional[str] = None
    main_image: Optional[str] = None
    image_2: Optional[str] = None
    image_3: Optional[str] = None
    image_4: Optional[str] = None
    category_id: int
    is_featured: bool = False
    is_new_arrival: bool = False
    is_bestseller: bool = False

class ProductCreate(ProductBase):
    variants: Optional[List[ProductVariantCreate]] = []

class Product(ProductBase):
    id: int
    created_at: datetime
    updated_at: datetime
    variants: List[ProductVariant] = []
    
    class Config:
        from_attributes = True 
        