from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class TokenPayload(BaseModel):
    sub: UUID
    exp: datetime
    iat: datetime
    nbf: datetime
    jti: UUID
    type: str