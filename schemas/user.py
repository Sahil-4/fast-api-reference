from typing import Optional, List, Literal
from pydantic import BaseModel, EmailStr
from datetime import datetime
from schemas.user_profile import UserProfileRead
from schemas.order import OrderRead


class UserBase(BaseModel):
    email: EmailStr
    role_id: int
    site_id: int


class UserCreate(UserBase):
    password_hash: str


class UserUpdate(BaseModel):
    password_hash: Optional[str] = None
    auth_key: Optional[str] = None
    role_id: Optional[int] = None
    site_id: Optional[int] = None
    updated_by: Optional[int] = None
    status: Optional[Literal["active", "inactive"]] = None


class UserRead(UserBase):
    id: int
    metadata_json: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    status: str
    profile: Optional[UserProfileRead] = None
    orders: Optional[List[OrderRead]] = []

    class Config:
        from_attributes = True
