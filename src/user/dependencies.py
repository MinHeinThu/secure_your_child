from fastapi.exceptions import HTTPException
from fastapi import Depends
# from typing import Annotated, AsyncGenerator
from fastapi.security import HTTPAuthorizationCredentials
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.database.session import get_db
from jwt.exceptions import InvalidTokenError
from src.security.jwt import oauth2_scheme, decode_access_token
from .exceptions import InvalidCredentialsException
from src.user.model import User

async def get_current_user(credentials : HTTPAuthorizationCredentials = Depends(oauth2_scheme), session: AsyncSession = Depends(get_db)) -> User:
    try:
        # token = credentials.token
        payload = decode_access_token(credentials.credentials)
        user_id = payload.sub

        if payload.type != "access":
            raise InvalidCredentialsException()

        query = await session.execute(select(User).where(User.id==user_id))
        result = query.scalar_one_or_none()
        if result is None:
            raise InvalidCredentialsException()
        return result
    except InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid Credentials")