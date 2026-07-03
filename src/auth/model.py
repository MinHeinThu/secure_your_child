from __future__ import annotations
from typing import TYPE_CHECKING
import uuid
from sqlalchemy.orm import mapped_column, Mapped, relationship
from sqlalchemy import ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
from sqlalchemy import DateTime

from src.database.base import TokenMixin

if TYPE_CHECKING:
    from src.user.model import User

class RefreshToken(TokenMixin):
    __tablename__ = "refresh_tokens"
    jti: Mapped[str] = mapped_column()
    user_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), ForeignKey("users.id"))
    family_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), default=uuid.uuid4)
    expires_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    revoked_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    user: Mapped["User"] = relationship("User",back_populates="refresh_tokens")


