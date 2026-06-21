from pydantic import BaseModel, Field, EmailStr, SecretStr, ConfigDict
import uuid
from datetime import datetime

class ParentBase(BaseModel):
    username: str = Field(min_length=3, max_length=30, pattern=r"[a-zA-Z0-9_]+$")
    email: EmailStr
    phone_number: str = Field(pattern=r"\+?[1-9\d{7,14}$]")

class ParentCreate(ParentBase):
    password: SecretStr = Field(min_length=8)

class ParentResponse(ParentBase):
    id: uuid.UUID
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)