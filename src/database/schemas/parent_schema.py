from pydantic import BaseModel, Field
import uuid
from datetime import datetime

class ParentBase(BaseModel):
    username: str
    email: str
    phone_number: str

class ParentCreate(ParentBase):
    password: str = Field(min_length=8)

class ParentResponse(ParentBase):
    id: uuid.UUID
    created_at: datetime
    model_config = {"from_attributes": True}