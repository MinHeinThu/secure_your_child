from datetime import datetime, timedelta, timezone
from uuid import uuid4

import jwt
from fastapi.security import HTTPBearer

from src.config.settings import settings
from .schema import TokenPayload

# ──────────────────────────────────────────────────────────────────────
# HTTPBearer extracts the token from the "Authorization: Bearer <tok>"
# header. FastAPI's Depends(oauth2_scheme) will return an
# HTTPAuthorizationCredentials object with .credentials = the raw token
# string and .scheme = "Bearer".
#
# We use HTTPBearer (not OAuth2PasswordBearer) because our login
# endpoint accepts JSON, not form-encoded data.
# ──────────────────────────────────────────────────────────────────────
oauth2_scheme = HTTPBearer()


def create_access_token(data: dict) -> str:
    """Create a signed JWT access token.

    Claims included:
        sub  — subject (the user ID, set by the caller)
        iat  — issued-at (UTC now)
        nbf  — not-before (UTC now — token valid immediately)
        exp  — expiry (UTC now + configured minutes)
        jti  — unique token ID (for future revocation)
        type — "access" (distinguishes from refresh tokens)
    """
    to_encode = data.copy()

    now = datetime.now(timezone.utc)
    expire = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({
        "exp": expire,
        "iat": now,
        "nbf": now,
        "jti": uuid4().hex,
        "type": "access",
    })

    # ── IMPORTANT: algorithm vs algorithms ──────────────────────────
    # jwt.encode() takes  `algorithm`  (singular) → a string
    # jwt.decode() takes  `algorithms` (plural)   → a list
    #
    # Passing a list to encode or a string to decode is a bug that can
    # mask algorithm-confusion attacks (CVE-2016-10555).
    # ────────────────────────────────────────────────────────────────
    encoded_jwt: str = jwt.encode(
        to_encode,
        settings.SECRET_KEY.get_secret_value(),
        algorithm=settings.ALGORITHM,       # ← string, NOT a list
    )

    return encoded_jwt

def create_refresh_token(data: dict) -> str:
    to_encode = data.copy()
    now = datetime.now(timezone.utc)

    expire = now + timedelta(days=settings.REFRESH_TOKEN_EXPIRE_DAYS)

    to_encode.update({
        "exp": expire,
        "iat": now,
        "nbf": now,
        "jti": uuid4().hex,
        "type": "refresh"
    })

    encoded_jwt: str = jwt.encode(to_encode, settings.SECRET_KEY.get_secret_value(), algorithm=settings.ALGORITHM)
    return encoded_jwt


def decode_access_token(token: str) -> TokenPayload:
    """Decode and verify a JWT access token.

    Raises jwt.InvalidTokenError (or a subclass) if the token is
    invalid, expired, or signed with an unexpected algorithm.
    """
    raw = jwt.decode(
        token,
        settings.SECRET_KEY.get_secret_value(),
        algorithms=[settings.ALGORITHM],    # ← list, NOT a string
    )

    payload = TokenPayload(**raw)
    if payload.type != "access":
        raise jwt.InvalidTokenError("Token is not a access token")
    return payload

def decode_refresh_token(token: str) -> TokenPayload:
    raw = jwt.decode(token, settings.SECRET_KEY.get_secret_value(), algorithms=[settings.ALGORITHM])

    payload = TokenPayload(**raw)

    if payload.type != "refresh":
        raise jwt.InvalidTokenError("Token is not a refresh token")
    
    return payload