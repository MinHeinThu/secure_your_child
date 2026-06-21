from fastapi import APIRouter, Depends, status

from .schema import ParentCreate, ParentResponse
from src.database.session import get_db
from .service import create_parent

parent_router = APIRouter(prefix="/api/v1",tags=["Parents"])


@parent_router.post("/register", response_model=ParentResponse, status_code=status.HTTP_201_CREATED)
async def create_parent_account(data: ParentCreate, session = Depends(get_db)) -> ParentResponse:
    parent = await create_parent(session, data)
    return parent

 