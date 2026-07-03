from typing import AsyncGenerator
from datetime import datetime, timezone
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from .exceptions import TokenNotFoundException, TokenExpiredException, TokenRevokeException
from .model import RefreshToken
from .schema import RefreshResponse

from src.security.jwt import decode_refresh_token, create_refresh_token, create_access_token

async def rotate_refresh_token(session: AsyncSession, token: str) -> RefreshResponse:
    payload = decode_refresh_token(token=token)

    query = select(RefreshToken).where(RefreshToken.jti == payload.jti)
    result = await session.execute(query)

    db_token = result.scalar_one_or_none()

    if not db_token:
        raise TokenNotFoundException()
    
    if db_token.revoked_at is not None:
        revoke_query = select(RefreshToken).where(RefreshToken.family_id == db_token.family_id)
        family_result = await session.execute(revoke_query)
        family_tokens = family_result.scalars().all()

        now = datetime.now(timezone.utc)
        for t in family_tokens:
            if t.revoked_at is None:
                t.revoked_at = now

        await session.commit()
        raise TokenRevokeException()
    if db_token.expires_at and db_token.expires_at < datetime.now(timezone.utc):
        raise TokenExpiredException()
    
    now = datetime.now(timezone.utc)
    db_token.revoked_at = now

    new_access_token = create_access_token({"sub": str(db_token.user_id)})
    new_refresh_token_jwt = create_refresh_token({"sub": str(db_token.user_id)})
    new_payload = decode_refresh_token(new_refresh_token_jwt)

    new_db_token = RefreshToken(
        jti=new_payload.jti,
        user_id=db_token.user_id,
        family_id=db_token.family_id,
        expires_at=new_payload.exp,
    )

    session.add(new_db_token)
    await session.commit()

    return RefreshResponse(
        access_token=new_access_token,
        refresh_token=new_refresh_token_jwt
    )

