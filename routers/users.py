from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlalchemy.orm import Session
from core.database import get_db
from core.security import verify_token
from models.user import User
from schemas.user import UserResponse, UserUpdate

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/me", response_model=UserResponse)
def get_current_user(request: Request, db: Session = Depends(get_db)):
    user_id: str = verify_token(request)
    user = db.query(User).filter(User.id == int(user_id)).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/", response_model=list[UserResponse])
def get_all_users(request: Request, db: Session = Depends(get_db)):
    user_id: str = verify_token(request)
    requester = db.query(User).filter(User.id == int(user_id)).first()
    if not requester or requester.role != "market_head":
        raise HTTPException(status_code=403, detail="Only market_head can view all users")
    
    users = db.query(User).all()
    return users

@router.patch("/{user_id}/deactivate")
def deactivate_user(user_id: int, request: Request, db: Session = Depends(get_db)):
    current_user_id: str = verify_token(request)
    requester = db.query(User).filter(User.id == int(current_user_id)).first()
    if not requester or requester.role != "market_head":
        raise HTTPException(status_code=403, detail="Only market_head can deactivate users")
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.is_active = False
    db.commit()
    return {"message": "User deactivated"}

@router.patch("/{user_id}/activate")
def activate_user(user_id: int, request: Request, db: Session = Depends(get_db)):
    current_user_id: str = verify_token(request)
    requester = db.query(User).filter(User.id == int(current_user_id)).first()
    if not requester or requester.role != "market_head":
        raise HTTPException(status_code=403, detail="Only market_head can activate users")
    
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.is_active = True
    db.commit()
    return {"message": "User activated"}
