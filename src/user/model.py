from sqlalchemy import Text
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import Enum 

from src.database.base import Base
from .enum import Role

class User(Base):
    __tablename__ = "users"
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    hashed_password: Mapped[str] = mapped_column(Text, nullable=False)
    email: Mapped[str] = mapped_column(nullable=False, index=True, unique=True)
    phone_number: Mapped[str] = mapped_column(nullable=True, unique=True)
    role: Mapped[Role] = mapped_column(Enum(Role), default=Role.USER, nullable=True)


    def __repr__(self):
        return f"User(id={self.id!r}), username={self.username!r}, email={self.email!r}"