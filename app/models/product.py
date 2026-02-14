from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from ..database import Base

class Category(Base):
    __tablename__ = "categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)  # Men, Women, Kids, Accessories
    description = Column(Text)
    image_url = Column(String)
    
    # Relationships
    products = relationship("Product", back_populates="category")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, index=True)  # "Cotton T-Shirt", "Denim Jeans"
    description = Column(Text)
    price = Column(Float, nullable=False)
    discount_price = Column(Float, nullable=True)
    
    # Clothing-specific fields
    brand = Column(String)  # Nike, Adidas, Zara, etc.
    material = Column(String)  # Cotton, Polyester, Denim, etc.
    gender = Column(String)  # Men, Women, Unisex
    subcategory = Column(String)  # T-Shirts, Jeans, Dresses, Jackets, Shoes
    
    # Images
    main_image = Column(String)  # Main product image
    image_2 = Column(String, nullable=True)  # Additional images
    image_3 = Column(String, nullable=True)
    image_4 = Column(String, nullable=True)
    
    category_id = Column(Integer, ForeignKey("categories.id"))
    is_featured = Column(Boolean, default=False)  # Show on homepage
    is_new_arrival = Column(Boolean, default=False)  # New arrivals section
    is_bestseller = Column(Boolean, default=False)  # Bestseller badge
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    category = relationship("Category", back_populates="products")
    variants = relationship("ProductVariant", back_populates="product", cascade="all, delete-orphan")
    cart_items = relationship("CartItem", back_populates="product")
    order_items = relationship("OrderItem", back_populates="product")


class ProductVariant(Base):
    """Different sizes and colors for each product"""
    __tablename__ = "product_variants"
    
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    
    size = Column(String, nullable=False)  # XS, S, M, L, XL, XXL or 28, 30, 32 for jeans
    color = Column(String, nullable=False)  # Black, White, Blue, Red, etc.
    color_code = Column(String)  # Hex code: #000000, #FFFFFF
    stock = Column(Integer, default=0)  # Stock for this specific size/color combination
    sku = Column(String, unique=True)  # Unique product code: TS-BLK-M-001
    
    # Relationships
    product = relationship("Product", back_populates="variants")
    cart_items = relationship("CartItem", back_populates="variant")
    order_items = relationship("OrderItem", back_populates="variant")