from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class SellerCreate(BaseModel):
    shop_name: str
    sector: str
    location: str

class SellerUpdate(BaseModel):
    shop_name: Optional[str] = None
    location: Optional[str] = None
    is_available: Optional[bool] = None

class SellerResponse(BaseModel):
    id: int
    user_id: int
    shop_name: str
    sector: str
    zone: str
    location: str
    is_available: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str
    description: str
    category: str
    price: float
    quantity_available: int

class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    quantity_available: Optional[int] = None
    is_available: Optional[bool] = None

class ProductResponse(BaseModel):
    id: int
    seller_id: int
    name: str
    description: str
    category: str
    price: float
    quantity_available: int
    is_available: bool
    created_at: datetime
    
    class Config:
        from_attributes = True

class MarketSectorResponse(BaseModel):
    key: str
    label: str
    zone: str
    seller_count: int
