from typing import Optional, List
from fastapi import APIRouter, status
from services.user_service import user_service
from schemas.user_schemas import UserCreate, UserUpdate, UserPatch, UserResponse

router = APIRouter()


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user: UserCreate):
    # [user] is req body
    return user_service.create(user)


@router.get("", response_model=List[UserResponse])
def list_users(username: Optional[str] = None, email: Optional[str] = None):
    # [username, email] are query params
    return user_service.list(username, email)


@router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int):
    # [user_id] are path
    return user_service.get(user_id)


@router.put("/{user_id}", response_model=UserResponse)
def update_user(user_id: int, user: UserUpdate):
    return user_service.update(user_id, user)


@router.patch("/{user_id}", response_model=UserResponse)
def patch_user(user_id: int, updates: UserPatch):
    return user_service.patch(user_id, updates)


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int):
    user_service.delete(user_id)
