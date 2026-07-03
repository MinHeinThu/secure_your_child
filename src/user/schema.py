from pydantic import BaseModel, Field, EmailStr, SecretStr, ConfigDict, field_validator
import uuid
from datetime import datetime
from uuid import UUID
from .enum import Role

import phonenumbers

class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=30, pattern=r"[a-zA-Z0-9_]+$")
    email: EmailStr
    phone_number: str 

    @field_validator("phone_number")
    @classmethod
    def validate_phone(cls, value: str) -> str:
        try:
            z = phonenumbers.parse(value, None)
            if not phonenumbers.is_valid_number(z):
                raise ValueError("Invalid phone number")
            return phonenumbers.format_number(z, phonenumbers.PhoneNumberFormat.E164)
        except phonenumbers.NumberParseException:
            raise ValueError("Invalid phone number")

class UserCreate(UserBase):
    password: SecretStr = Field(min_length=8)

class UserResponse(UserBase):
    id: uuid.UUID
    role: Role
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    token: str
    token_type: str = "bearer"

class UserLoginInfo(BaseModel):
    id: UUID
    email: EmailStr
    role: Role

class LoginResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserLoginInfo
