from typing import AsyncGenerator
from fastapi import APIRouter, Depends, status
from src.database.schemas.parent_schema import ParentCreate, ParentResponse
from src.database.db.db_engine import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from src.database.models.parent import Parent
from src.security.pw_hash import pass_hashing

parent_router = APIRouter(tags=["Parent"])


@parent_router.post("/v1/auth/register", response_model=ParentResponse, status_code=status.HTTP_201_CREATED)
async def create_account(data: ParentCreate, session: AsyncSession = Depends(get_db)) -> ParentResponse:
    new_parent = Parent(
        username=data.username,
        hashed_password= pass_hashing(data.password),
        email=data.email,
        phone_number = data.phone_number
    )

    session.add(new_parent)
    await session.commit()

    await session.refresh(new_parent)
    return new_parent