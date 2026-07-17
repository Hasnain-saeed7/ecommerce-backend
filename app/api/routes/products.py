# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from typing import List

# from app.database import get_db
# from app.models.product import Product, Category, ProductVariant
# from app.schemas.product import (
#     Product as ProductSchema,
#     ProductCreate,
#     Category as CategorySchema,
#     CategoryCreate
# )

# router = APIRouter()

# # Category endpoints
# @router.get("/categories", response_model=List[CategorySchema])
# def get_categories(db: Session = Depends(get_db)):
#     """Get all categories"""
#     categories = db.query(Category).all()
#     return categories

# @router.post("/categories", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
# def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
#     """Create a new category"""
#     db_category = Category(**category.dict())
#     db.add(db_category)
#     db.commit()
#     db.refresh(db_category)
#     return db_category

# # Product endpoints
# @router.get("/", response_model=List[ProductSchema])
# def get_products(
#     skip: int = 0,
#     limit: int = 100,
#     category_id: int = None,
#     gender: str = None,
#     is_featured: bool = None,
#     is_new_arrival: bool = None,
#     db: Session = Depends(get_db)
# ):
#     """Get all products with optional filters"""
#     query = db.query(Product)
    
#     if category_id:
#         query = query.filter(Product.category_id == category_id)
#     if gender:
#         query = query.filter(Product.gender == gender)
#     if is_featured is not None:
#         query = query.filter(Product.is_featured == is_featured)
#     if is_new_arrival is not None:
#         query = query.filter(Product.is_new_arrival == is_new_arrival)
    
#     products = query.offset(skip).limit(limit).all()
#     return products

# @router.get("/{product_id}", response_model=ProductSchema)
# def get_product(product_id: int, db: Session = Depends(get_db)):
#     """Get a single product by ID"""
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
#     return product

# @router.post("/", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
# def create_product(product: ProductCreate, db: Session = Depends(get_db)):
#     """Create a new product with variants"""
#     # Create product
#     product_data = product.dict(exclude={'variants'})
#     db_product = Product(**product_data)
#     db.add(db_product)
#     db.commit()
#     db.refresh(db_product)
    
#     # Create variants
#     if product.variants:
#         for variant in product.variants:
#             db_variant = ProductVariant(**variant.dict(), product_id=db_product.id)
#             db.add(db_variant)
#         db.commit()
#         db.refresh(db_product)
    
#     return db_product

# @router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
# def delete_product(product_id: int, db: Session = Depends(get_db)):
#     """Delete a product"""
#     product = db.query(Product).filter(Product.id == product_id).first()
#     if not product:
#         raise HTTPException(status_code=404, detail="Product not found")
    
#     db.delete(product)
#     db.commit()
#     return None






























from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.product import Product, Category, ProductVariant
from app.schemas.product import (
    Product as ProductSchema,
    ProductCreate,
    Category as CategorySchema,
    CategoryCreate
)

router = APIRouter()

@router.get("/categories", response_model=List[CategorySchema])
def get_categories(db: Session = Depends(get_db)):
    categories = db.query(Category).all()
    return categories

@router.post("/categories", response_model=CategorySchema, status_code=status.HTTP_201_CREATED)
def create_category(category: CategoryCreate, db: Session = Depends(get_db)):
    db_category = Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

@router.get("/", response_model=List[ProductSchema])
def get_products(
    skip: int = 0,
    limit: int = 100,
    category_id: int = None,
    gender: str = None,
    is_featured: bool = None,
    is_new_arrival: bool = None,
    is_bestseller: bool = None,
    db: Session = Depends(get_db)
):
    query = db.query(Product)
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    if gender:
        query = query.filter(Product.gender == gender)
    if is_featured is not None:
        query = query.filter(Product.is_featured == is_featured)
    if is_new_arrival is not None:
        query = query.filter(Product.is_new_arrival == is_new_arrival)
    if is_bestseller is not None:
        query = query.filter(Product.is_bestseller == is_bestseller)
    
    products = query.offset(skip).limit(limit).all()
    return products

@router.get("/{product_id}", response_model=ProductSchema)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductSchema, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    product_data = product.dict(exclude={'variants'})
    db_product = Product(**product_data)
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    
    if product.variants:
        for variant in product.variants:
            db_variant = ProductVariant(**variant.dict(), product_id=db_product.id)
            db.add(db_variant)
        db.commit()
        db.refresh(db_product)
    
    return db_product

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db.delete(product)
    db.commit()
    return None