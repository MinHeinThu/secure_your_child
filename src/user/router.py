from fastapi import APIRouter, Depends, status
from .model import User
from .schema import UserCreate, UserResponse, UserLogin, LoginResponse
from src.database.session import get_db
from .service import create_user, login_user
from .dependencies import get_current_user

user_router = APIRouter(prefix="/api/v1",tags=["Users"])


@user_router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user_account(data: UserCreate, session = Depends(get_db)) -> UserResponse:
    user = await create_user(session, data)
    return user

@user_router.post("/login", response_model=LoginResponse, status_code=status.HTTP_200_OK)
async def login_user_account(data: UserLogin, session = Depends(get_db)) -> LoginResponse:
    return await login_user(session, data)


@user_router.get("/me", status_code=status.HTTP_200_OK, response_model=UserResponse)
async def current_user_info(current_user: User = Depends(get_current_user)):
    return current_user