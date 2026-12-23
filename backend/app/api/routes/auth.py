from fastapi import APIRouter, HTTPException

from app.schemas.user import UserCreate, UserResponse
from app.api.dependencies import DBSession
from app.models.user import User
from app.core.security import hash_password
from app.schemas.auth import Login, Token
from app.core.security import verify_password, create_access_token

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

@auth_router.post("/login", status_code=200, response_model=Token)
async def login(db: DBSession, data: Login):
    user = db.query(User).filter(User.email==data.email).first()
    
    if not user:
        raise HTTPException(status_code=401, detail="invalid credentials")
    elif not verify_password(data.password.get_secret_value(), user.hashed_password):
        raise HTTPException(status_code=401, detail="invalid credentials")
    
    return {
        "access_token": create_access_token(user.id),
        "token_type": "Bearer"
    }