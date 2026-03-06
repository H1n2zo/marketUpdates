from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from datetime import datetime
from core.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, index=True)
    full_name = Column(String(255))
    password = Column(String(255))
    role = Column(String(50))  # buyer, seller, market_head
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    seller = relationship("Seller", back_populates="owner", uselist=False)
    products = relationship("Product", back_populates="seller_ref")

class Seller(Base):
    __tablename__ = "sellers"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    shop_name = Column(String(255))
    sector = Column(String(50))  # fish, meat, fruits_and_vegetables, tools_and_materials, other
    zone = Column(String(10))    # Zone A, B, C, D, E
    location = Column(String(255))
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    owner = relationship("User", back_populates="seller")
    products = relationship("Product", back_populates="seller")

class Product(Base):
    __tablename__ = "products"
    
    id = Column(Integer, primary_key=True)
    seller_id = Column(Integer, ForeignKey("sellers.id"))
    name = Column(String(255))
    description = Column(Text)
    category = Column(String(50))
    price = Column(Float)
    quantity_available = Column(Integer)
    is_available = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    seller = relationship("Seller", back_populates="products")
    seller_ref = relationship("User", back_populates="products", foreign_keys=[seller_id])
