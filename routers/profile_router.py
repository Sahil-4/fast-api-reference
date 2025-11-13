from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from schemas.user_profile import UserProfileCreate, UserProfileRead, UserProfileUpdate
from services.profile_service import UserProfileService
from repositories.profile import UserProfileRepository

router = APIRouter(prefix="/profiles", tags=["User Profiles"])
profile_service = UserProfileService(UserProfileRepository())


@router.get("", response_model=list[UserProfileRead])
async def list_profiles(
    limit: int = 50, offset: int = 0, db: AsyncSession = Depends(get_db)
):
    return await profile_service.list_profiles(db, limit, offset)


@router.get("/{profile_id}", response_model=UserProfileRead)
async def get_profile(profile_id: int, db: AsyncSession = Depends(get_db)):
    return await profile_service.get_profile(db, profile_id)


@router.get("/by-user/{user_id}", response_model=UserProfileRead)
async def get_profile_by_user(user_id: int, db: AsyncSession = Depends(get_db)):
    return await profile_service.get_by_user(db, user_id)


@router.post("", response_model=UserProfileRead, status_code=status.HTTP_201_CREATED)
async def create_profile(data: UserProfileCreate, db: AsyncSession = Depends(get_db)):
    return await profile_service.create_profile(db, data)


@router.put("/{profile_id}", response_model=UserProfileRead)
async def update_profile(
    profile_id: int, data: UserProfileUpdate, db: AsyncSession = Depends(get_db)
):
    return await profile_service.update_profile(db, profile_id, data)


@router.delete("/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_profile(profile_id: int, db: AsyncSession = Depends(get_db)):
    await profile_service.delete_profile(db, profile_id)
