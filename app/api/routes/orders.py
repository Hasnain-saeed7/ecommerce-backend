# from fastapi import APIRouter, Depends, HTTPException, status
# from sqlalchemy.orm import Session
# from typing import List
# import random
# import string

# from app.database import get_db
# from app.models.order import Order, OrderItem
# from app.models.cart import CartItem
# from app.models.user import User
# from app.schemas.order import OrderSchema, OrderCreate
# from app.core.dependencies import get_current_active_user

# router = APIRouter()

# def generate_order_number():
#     """Generate unique order number"""
#     random_str = ''.join(random.choices(string.digits, k=6))
#     return f"ORD-{random_str}"

# @router.get("/", response_model=List[OrderSchema])
# def get_orders(
#     current_user: User = Depends(get_current_active_user),
#     db: Session = Depends(get_db)
# ):
#     """Get all orders for current user"""
#     orders = db.query(Order).filter(Order.user_id == current_user.id).order_by(Order.created_at.desc()).all()
#     return orders

# @router.get("/{order_id}", response_model=OrderSchema)
# def get_order(
#     order_id: int,
#     current_user: User = Depends(get_current_active_user),
#     db: Session = Depends(get_db)
# ):
#     """Get a specific order"""
#     order = db.query(Order).filter(
#         Order.id == order_id,
#         Order.user_id == current_user.id
#     ).first()
    
#     if not order:
#         raise HTTPException(status_code=404, detail="Order not found")
    
#     return order

# @router.post("/", response_model=OrderSchema, status_code=status.HTTP_201_CREATED)
# def create_order(
#     order_data: OrderCreate,
#     current_user: User = Depends(get_current_active_user),
#     db: Session = Depends(get_db)
# ):
#     """Create a new order"""
#     # Calculate totals
#     subtotal = sum(item.price * item.quantity for item in order_data.items)
#     shipping_cost = 50.0 if subtotal < 1000 else 0.0  # Free shipping over 1000
#     tax = subtotal * 0.1  # 10% tax
#     total_amount = subtotal + shipping_cost + tax
    
#     # Create order
#     order = Order(
#         order_number=generate_order_number(),
#         user_id=current_user.id,
#         subtotal=subtotal,
#         shipping_cost=shipping_cost,
#         tax=tax,
#         total_amount=total_amount,
#         shipping_name=order_data.shipping_name,
#         shipping_email=order_data.shipping_email,
#         shipping_phone=order_data.shipping_phone,
#         shipping_address=order_data.shipping_address,
#         shipping_city=order_data.shipping_city,
#         shipping_state=order_data.shipping_state,
#         shipping_zipcode=order_data.shipping_zipcode,
#         shipping_country=order_data.shipping_country,
#         payment_method=order_data.payment_method,
#         notes=order_data.notes
#     )
    
#     db.add(order)
#     db.commit()
#     db.refresh(order)
    
#     # Create order items
#     for item in order_data.items:
#         order_item = OrderItem(
#             order_id=order.id,
#             product_id=item.product_id,
#             variant_id=item.variant_id,
#             product_name=item.product_name,
#             size=item.size,
#             color=item.color,
#             quantity=item.quantity,
#             price=item.price
#         )
#         db.add(order_item)
    
#     db.commit()
    
#     # Clear cart after order
#     db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
#     db.commit()
    
#     db.refresh(order)
#     return order








from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.order import Order, OrderItem
from app.models.cart import CartItem
from app.models.product import Product, ProductVariant
from app.core.dependencies import get_current_active_user
from app.models.user import User
import uuid

router = APIRouter()

@router.post("/")
def create_order(order_data: dict, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    try:
        # Calculate totals from cart
        cart_items = db.query(CartItem).filter(CartItem.user_id == current_user.id).all()
        
        if not cart_items:
            raise HTTPException(status_code=400, detail="Cart is empty")
        
        subtotal = 0
        for item in cart_items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            price = product.discount_price or product.price
            subtotal += float(price) * item.quantity

        shipping_cost = 0 if subtotal > 100 else 10
        tax = subtotal * 0.05
        total = subtotal + shipping_cost + tax

        # Create order
        order = Order(
            order_number=str(uuid.uuid4())[:8].upper(),
            user_id=current_user.id,
            subtotal=subtotal,
            shipping_cost=shipping_cost,
            tax=tax,
            total_amount=total,
            shipping_name=order_data.get('shipping_name', ''),
            shipping_email=order_data.get('shipping_email', ''),
            shipping_phone=order_data.get('shipping_phone', ''),
            shipping_address=order_data.get('shipping_address', ''),
            shipping_city=order_data.get('shipping_city', ''),
            shipping_state=order_data.get('shipping_state', ''),
            shipping_zipcode=order_data.get('shipping_zipcode', ''),
            shipping_country=order_data.get('shipping_country', 'Pakistan'),
            payment_method=order_data.get('payment_method', 'cod'),
            notes=order_data.get('notes', ''),
            status='pending',
            payment_status='pending'
        )
        db.add(order)
        db.flush()

        # Create order items
        for item in cart_items:
            product = db.query(Product).filter(Product.id == item.product_id).first()
            variant = db.query(ProductVariant).filter(ProductVariant.id == item.variant_id).first()
            price = product.discount_price or product.price

            order_item = OrderItem(
                order_id=order.id,
                product_id=item.product_id,
                variant_id=item.variant_id,
                product_name=product.name,
                size=variant.size if variant else '',
                color=variant.color if variant else '',
                quantity=item.quantity,
                price=float(price)
            )
            db.add(order_item)

        # Clear cart
        db.query(CartItem).filter(CartItem.user_id == current_user.id).delete()
        db.commit()
        db.refresh(order)

        return {
            "id": order.id,
            "order_number": order.order_number,
            "total_amount": order.total_amount,
            "status": order.status,
            "payment_method": order.payment_method
        }

    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(e))


@router.get("/")
def get_orders(db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    orders = db.query(Order).filter(Order.user_id == current_user.id).order_by(Order.created_at.desc()).all()
    return orders


@router.get("/{order_id}")
def get_order(order_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_active_user)):
    order = db.query(Order).filter(Order.id == order_id, Order.user_id == current_user.id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order