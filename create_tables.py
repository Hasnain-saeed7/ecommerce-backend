from app.database import engine, Base
from app.models import user, product, cart, order, blog

print("Creating database tables...")

# This will create all tables
Base.metadata.create_all(bind=engine)

print("✅ All tables created successfully!")
print("\nTables created:")
print("- users")
print("- categories")
print("- products")
print("- product_variants")
print("- cart_items")
print("- orders")
print("- order_items")
print("- blog_posts")