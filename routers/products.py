from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from core.database import get_db
from core.security import verify_token
from models.user import User, Seller, Product
from schemas.market import ProductCreate, ProductUpdate, ProductResponse

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=list[ProductResponse])
def list_products(
    search: str = Query(None),
    category: str = Query(None),
    availability: bool = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Product)
    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))
    if category:
        query = query.filter(Product.category == category)
    if availability is not None:
        query = query.filter(Product.is_available == availability)
    return query.all()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.get("/{product_id}/sellers")
def get_product_sellers(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    sellers = db.query(Seller).join(Product).filter(Product.name == product.name).all()
    return sellers

@router.post("/", response_model=ProductResponse)
def create_product(
    product: ProductCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    seller = db.query(Seller).filter(Seller.user_id == int(user_id)).first()
    if not seller:
        raise HTTPException(status_code=403, detail="Only sellers can add products")
    
    new_product = Product(
        seller_id=seller.id,
        name=product.name,
        description=product.description,
        category=product.category,
        price=product.price,
        quantity_available=product.quantity_available
    )
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product

@router.patch("/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_update: ProductUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    if product.seller_id != db.query(Seller).filter(Seller.user_id == int(user_id)).first().id:
        raise HTTPException(status_code=403, detail="Can only update your own products")
    
    if product_update.name:
        product.name = product_update.name
    if product_update.description:
        product.description = product_update.description
    if product_update.price:
        product.price = product_update.price
    if product_update.quantity_available is not None:
        product.quantity_available = product_update.quantity_available
    if product_update.is_available is not None:
        product.is_available = product_update.is_available
    
    db.commit()
    db.refresh(product)
    return product

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    seller = db.query(Seller).filter(Seller.user_id == int(user_id)).first()
    if product.seller_id != seller.id:
        raise HTTPException(status_code=403, detail="Can only delete your own products")
    
    db.delete(product)
    db.commit()
    return {"message": "Product deleted"}
