from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from core.database import get_db
from core.security import hash_password, verify_password, create_access_token
from models.user import User
from schemas.user import UserRegister, UserLogin, UserResponse
from datetime import timedelta

router = APIRouter(prefix="/auth", tags=["auth"])

SECTOR_ZONES = {
    "fish": "Zone A",
    "meat": "Zone B",
    "fruits_and_vegetables": "Zone C",
    "tools_and_materials": "Zone D",
    "other": "Zone E"
}

@router.post("/register")
def register(user: UserRegister, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = hash_password(user.password)
    new_user = User(
        email=user.email,
        full_name=user.full_name,
        password=hashed_password,
        role=user.role
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    access_token = create_access_token(data={"sub": str(new_user.id)})
    return {
        "user": UserResponse.from_orm(new_user),
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/login")
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
    if not db_user or not verify_password(user.password, db_user.password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not db_user.is_active:
        raise HTTPException(status_code=403, detail="User account is deactivated")
    
    access_token = create_access_token(data={"sub": str(db_user.id)})
    return {
        "user": UserResponse.from_orm(db_user),
        "access_token": access_token,
        "token_type": "bearer"
    }
