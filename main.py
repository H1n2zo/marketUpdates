from fastapi import FastAPI
from core.database import Base, engine
from routers import auth, users, sellers, products, market

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Online Market API",
    description="A FastAPI backend for an online market with multiple sellers and products",
    version="1.0.0"
)

# Include routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(sellers.router)
app.include_router(products.router)
app.include_router(market.router)

@app.get("/", tags=["root"])
def read_root():
    return {
        "message": "Welcome to Online Market API",
        "docs": "Visit /docs for interactive API documentation"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
