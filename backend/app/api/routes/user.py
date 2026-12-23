from typing import Annotated
from fastapi import APIRouter, Depends

from app.api.dependencies import get_current_user
from app.schemas.user import UserResponse
from app.models.user import User

user_router = APIRouter(prefix="/users", tags=["USERS"], dependencies=[Depends(get_current_user)])

@user_router.get("/me", status_code=200, response_model=UserResponse)
async def get_me(current_user: Annotated[User, Depends(get_current_user)]):
    return current_user