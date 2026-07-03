from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from src.database.session import get_db
from .schema import RefreshRequest, RefreshResponse
from .service import rotate_refresh_token

auth_router = APIRouter(prefix="/api/v1", tags=["Auth"])

@auth_router.post("/refresh", status_code=status.HTTP_200_OK, response_model=RefreshResponse)
async def refresh_token(data: RefreshRequest, session: AsyncSession = Depends(get_db)) -> RefreshResponse:
    return await rotate_refresh_token(session, data.refresh_token)