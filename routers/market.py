from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from core.database import get_db
from models.user import Seller, Product
from schemas.market import MarketSectorResponse

router = APIRouter(prefix="/market", tags=["market"])

SECTORS = {
    "fish": {"label": "Fish & Seafood", "zone": "Zone A"},
    "meat": {"label": "Meat", "zone": "Zone B"},
    "fruits_and_vegetables": {"label": "Fruits & Vegetables", "zone": "Zone C"},
    "tools_and_materials": {"label": "Tools & Materials", "zone": "Zone D"},
    "other": {"label": "General / Other", "zone": "Zone E"}
}

@router.get("/sectors", response_model=list[MarketSectorResponse])
def get_market_sectors(db: Session = Depends(get_db)):
    sectors_list = []
    for key, info in SECTORS.items():
        seller_count = db.query(func.count(Seller.id)).filter(Seller.sector == key).scalar()
        sectors_list.append(MarketSectorResponse(
            key=key,
            label=info["label"],
            zone=info["zone"],
            seller_count=seller_count or 0
        ))
    return sectors_list

@router.get("/sectors/{sector}/sellers")
def get_sector_sellers(sector: str, db: Session = Depends(get_db)):
    sellers = db.query(Seller).filter(Seller.sector == sector).all()
    return sellers
