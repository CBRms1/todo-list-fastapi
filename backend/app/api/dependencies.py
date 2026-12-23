from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jwt.exceptions import PyJWTError
import jwt

from app.core.database import get_db
from app.core.config import settings
from app.models.user import User

DBSession = Annotated[Session, Depends(get_db)]

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], db: DBSession) -> User:
    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=[settings.algorithm]
        )
        user_id = int(payload.get("sub"))
    except PyJWTError:
        raise HTTPException(status_code=401, detail="Access denied")
    
    user = db.query(User).filter(User.id==user_id).first()
    
    if not user:
        raise HTTPException(status_code=401, detail="Access denied")

    return user