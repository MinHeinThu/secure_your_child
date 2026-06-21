from src.database.base import Base
from sqlalchemy import Text
from sqlalchemy.orm import mapped_column, Mapped

class Parent(Base):
    __tablename__ = "parents"
    username: Mapped[str] = mapped_column(nullable=False, unique=True)
    hashed_password: Mapped[str] = mapped_column(Text, nullable=False)
    email: Mapped[str] = mapped_column(nullable=False, index=True, unique=True)
    phone_number: Mapped[str] = mapped_column(nullable=True, unique=True)


    def __repr__(self):
        return f"Parent(id={self.id!r}), username={self.username!r}, email={self.email!r}"