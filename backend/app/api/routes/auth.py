from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate, UserResponse
from app.api.dependencies import DBSession
from app.models.user import User
from app.core.security import hash_password

auth_router = APIRouter(prefix="/auth", tags=["AUTH"])

@auth_router.post("/register", status_code=201, response_model=UserResponse)
async def register(db: DBSession, data: UserCreate):
    username_already_exists = db.query(User).filter(User.username==data.username).first()
    
    if username_already_exists:
        raise HTTPException(status_code=409, detail="username already exists")
    
    email_already_exists = db.query(User).filter(User.email==data.email).first()
    
    if email_already_exists:
        raise HTTPException(status_code=409, detail="email already exists")
    
    new_user = User(
        username=data.username,
        email=data.email,
        hashed_password=hash_password(data.password.get_secret_value())
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    return new_user