from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from repositories.base import BaseRepository
from models.user_profile import UserProfile


class UserProfileRepository(BaseRepository[UserProfile]):
    def __init__(self):
        super().__init__(UserProfile)

    async def get_by_user_id(
        self, db: AsyncSession, user_id: int
    ) -> UserProfile | None:
        result = await db.execute(
            select(UserProfile).where(UserProfile.user_id == user_id)
        )
        return result.scalars().first()

user_profile_repository = UserProfileRepository()
