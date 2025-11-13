from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status
from repositories.profile import UserProfileRepository
from schemas.user_profile import UserProfileCreate, UserProfileUpdate
from models.user_profile import UserProfile


class UserProfileService:
    """Business logic for user profile operations."""

    def __init__(self, repo: UserProfileRepository):
        self.repo = repo

    async def get_profile(self, db: AsyncSession, profile_id: int) -> UserProfile:
        profile = await self.repo.get(db, profile_id)
        if not profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Profile not found",
            )
        return profile

    async def get_by_user(self, db: AsyncSession, user_id: int) -> UserProfile:
        profile = await self.repo.get_by_user_id(db, user_id)
        if not profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Profile not found for user {user_id}",
            )
        return profile

    async def list_profiles(self, db: AsyncSession, limit: int = 50, offset: int = 0):
        return await self.repo.list(db, limit=limit, offset=offset)

    async def create_profile(
        self, db: AsyncSession, data: UserProfileCreate
    ) -> UserProfile:
        # ensure one profile per user
        existing = await self.repo.get_by_user_id(db, data.user_id)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User profile already exists",
            )
        return await self.repo.create(db, data.model_dump())

    async def update_profile(
        self, db: AsyncSession, profile_id: int, data: UserProfileUpdate
    ) -> UserProfile:
        profile = await self.get_profile(db, profile_id)
        return await self.repo.update(db, profile, data.model_dump(exclude_unset=True))

    async def delete_profile(self, db: AsyncSession, profile_id: int) -> None:
        profile = await self.repo.get(db, profile_id)
        if not profile:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="Profile not found"
            )
        await self.repo.delete(db, profile_id)
