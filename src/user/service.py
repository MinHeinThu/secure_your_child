from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession
from .exceptions import DuplicatedUsername,DuplicatedEmailException, DuplicatedPhoneNumberException, InvalidCredentialsException
from sqlalchemy import select
import uuid

from src.security.password import hash_password, verify_password, DUMMY_HASH
from src.security.jwt import create_access_token, create_refresh_token, decode_refresh_token
from src.auth.model import RefreshToken

from .schema import UserCreate, UserLogin, LoginResponse, UserLoginInfo
from .model import User


async def create_user(session: AsyncSession, data: UserCreate) -> User:
    # Check for duplicate username
    username_query = select(User).where(User.username == data.username)
    result_username = await session.execute(username_query)
    if result_username.scalar_one_or_none():
        raise DuplicatedUsername()

    # Check for duplicate email
    email_query = select(User).where(User.email == data.email)
    result_email = await session.execute(email_query)
    if result_email.scalar_one_or_none():
        raise DuplicatedEmailException()

    # Check for duplicate phone number
    phone_query = select(User).where(User.phone_number == data.phone_number)
    result_phone_number = await session.execute(phone_query)
    if result_phone_number.scalar_one_or_none():
        raise DuplicatedPhoneNumberException()

    hashed_password = hash_password(data.password.get_secret_value())
    new_user = User(
        username=data.username,
        hashed_password=hashed_password,
        email=data.email,
        phone_number=data.phone_number,
    )

    session.add(new_user)
    await session.commit()
    await session.refresh(new_user)
    return new_user


async def login_user(session: AsyncSession, data: UserLogin) -> LoginResponse:
    query = select(User).where(User.email == data.email)
    result = await session.execute(query)
    user = result.scalar_one_or_none()

    # ── Constant-time credential check ──────────────────────────────
    # SECURITY: Both "user not found" and "wrong password" MUST take
    # the same amount of time.  If we skip Argon2 when the user
    # doesn't exist, an attacker can enumerate valid emails by
    # measuring response latency (~5 ms vs ~150 ms).
    #
    # Solution: when the user is not found, we still run verify_password
    # against a pre-computed DUMMY_HASH.  The result is irrelevant —
    # we always raise InvalidCredentialsException afterwards — but the
    # Argon2 work makes both paths take ~150 ms.
    # ────────────────────────────────────────────────────────────────
    if not user:
        # User doesn't exist — burn the same CPU time as a real check
        verify_password(plain_password=data.password, hashed_password=DUMMY_HASH)
        raise InvalidCredentialsException()

    if not verify_password(plain_password=data.password, hashed_password=user.hashed_password):
        raise InvalidCredentialsException()

    access_token = create_access_token({"sub": str(user.id)})

    refresh_token = create_refresh_token({"sub": str(user.id)})

    payload = decode_refresh_token(refresh_token)

    db_token = RefreshToken(
        jti=payload.jti,
        user_id=user.id,
        family_id=uuid.uuid4(),
        expires_at=payload.exp,
    )

    session.add(db_token)
    await session.commit()

    return LoginResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        user=UserLoginInfo(id=user.id, email=user.email,
        role=user.role)
    )

