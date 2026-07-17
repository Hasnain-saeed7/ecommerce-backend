from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import auth, products, cart, orders, blog

app = FastAPI(title="E-commerce API", version="1.0.0", description="Clothing E-commerce Backend API")

allowed_origins = [
    "https://ecommerce-frontend-g2b5.vercel.app",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

# CORS configuration for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_origin_regex=r"https://.*\.vercel\.app",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routes
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(products.router, prefix="/api/products", tags=["Products"])
app.include_router(cart.router, prefix="/api/cart", tags=["Cart"])
app.include_router(orders.router, prefix="/api/orders", tags=["Orders"])
app.include_router(blog.router, prefix="/api/blog", tags=["Blog"])

@app.get("/")
def read_root():
    return {
        "message": "E-commerce API is running",
        "version": "1.0.0",
        "docs": "/docs"
    }

@app.get("/health")
def health_check():
    return {"status": "healthy"}