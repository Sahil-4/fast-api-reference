from typing import Optional
from pydantic import BaseModel, Field


class UserBase(BaseModel):
    username: str = Field(..., examples=["john_doe"])
    email: str = Field(..., examples=["john@example.com"])
    bio: Optional[str] = Field(None)


class UserCreate(UserBase):
    password: str = Field(..., examples=["strongpass"])


class UserUpdate(UserBase):
    password: str = Field(..., examples=["updatedpass"])


class UserPatch(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    bio: Optional[str] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    id: int
