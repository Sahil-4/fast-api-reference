from typing import Optional
from pydantic import BaseModel
from datetime import date, datetime
from models.common_enums import GenderEnum, NewsletterEnum, StatusEnum


class UserProfileBase(BaseModel):
    first_name: str
    last_name: str


class UserProfileRead(UserProfileBase):
    id: int
    user_id: int
    gender: Optional[str] = None
    date_of_birth: Optional[date] = None
    phone: Optional[str] = None
    metadata_json: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    status: str

    class Config:
        from_attributes = True


class UserProfileCreate(UserProfileBase):
    user_id: int
    created_by: int
    updated_by: int


class UserProfileUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    gender: Optional[GenderEnum] = None
    date_of_birth: Optional[date] = None
    avatar: Optional[int] = None
    ba_address: Optional[str] = None
    ba_city: Optional[str] = None
    ba_country: Optional[str] = None
    ba_zip_code: Optional[str] = None
    sa_address: Optional[str] = None
    sa_city: Optional[str] = None
    sa_country: Optional[str] = None
    sa_zip_code: Optional[str] = None
    phone: Optional[str] = None
    newsletters: Optional[NewsletterEnum] = None
    metadata_json: Optional[dict] = None
    updated_by: Optional[int] = None
    status: Optional[StatusEnum] = None
