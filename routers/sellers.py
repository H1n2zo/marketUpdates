from fastapi import APIRouter, Depends, HTTPException, Query, Request
from sqlalchemy.orm import Session
from sqlalchemy import func
from core.database import get_db
from core.security import verify_token
from models.user import User, Seller, Product
from schemas.market import SellerCreate, SellerUpdate, SellerResponse

router = APIRouter(prefix="/sellers", tags=["sellers"])

SECTOR_ZONES = {
    "fish": "Zone A",
    "meat": "Zone B",
    "fruits_and_vegetables": "Zone C",
    "tools_and_materials": "Zone D",
    "other": "Zone E"
}

@router.get("/", response_model=list[SellerResponse])
def list_sellers(
    sector: str = Query(None),
    availability: bool = Query(None),
    db: Session = Depends(get_db)
):
    query = db.query(Seller)
    if sector:
        query = query.filter(Seller.sector == sector)
    if availability is not None:
        query = query.filter(Seller.is_available == availability)
    return query.all()

@router.get("/{seller_id}", response_model=SellerResponse)
def get_seller(seller_id: int, db: Session = Depends(get_db)):
    seller = db.query(Seller).filter(Seller.id == seller_id).first()
    if not seller:
        raise HTTPException(status_code=404, detail="Seller not found")
    return seller

@router.post("/", response_model=SellerResponse)
def create_seller(
    seller: SellerCreate,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user or user.role not in ["seller", "market_head"]:
        raise HTTPException(status_code=403, detail="Only sellers can create shops")
    
    existing_seller = db.query(Seller).filter(Seller.user_id == int(user_id)).first()
    if existing_seller:
        raise HTTPException(status_code=400, detail="User already has a shop")
    
    zone = SECTOR_ZONES.get(seller.sector, "Zone E")
    
    new_seller = Seller(
        user_id=int(user_id),
        shop_name=seller.shop_name,
        sector=seller.sector,
        zone=zone,
        location=seller.location
    )
    db.add(new_seller)
    db.commit()
    db.refresh(new_seller)
    return new_seller

@router.patch("/{seller_id}", response_model=SellerResponse)
def update_seller(
    seller_id: int,
    seller_update: SellerUpdate,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    seller = db.query(Seller).filter(Seller.id == seller_id).first()
    if not seller:
        raise HTTPException(status_code=404, detail="Seller not found")
    
    if seller.user_id != int(user_id):
        raise HTTPException(status_code=403, detail="Can only update your own shop")
    
    if seller_update.shop_name:
        seller.shop_name = seller_update.shop_name
    if seller_update.location:
        seller.location = seller_update.location
    if seller_update.is_available is not None:
        seller.is_available = seller_update.is_available
    
    db.commit()
    db.refresh(seller)
    return seller

@router.delete("/{seller_id}")
def delete_seller(
    seller_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    user_id: str = verify_token(request)
    seller = db.query(Seller).filter(Seller.id == seller_id).first()
    if not seller:
        raise HTTPException(status_code=404, detail="Seller not found")
    
    requester = db.query(User).filter(User.id == int(user_id)).first()
    if seller.user_id != int(user_id) and requester.role != "market_head":
        raise HTTPException(status_code=403, detail="Only market_head can delete other sellers")
    
    db.delete(seller)
    db.commit()
    return {"message": "Seller deleted"}
