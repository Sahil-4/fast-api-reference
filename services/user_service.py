from sqlalchemy.ext.asyncio import AsyncSession
from repositories.user import UserRepository
from schemas.user import UserCreate
from models.user import User
from fastapi import HTTPException, status


class UserService:
    """Business logic for user operations."""

    def __init__(self, repo: UserRepository):
        self.repo = repo

    async def get_user(self, db: AsyncSession, user_id: int) -> User:
        user = await self.repo.get(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return user

    async def get_with_profile_and_orders(self, db: AsyncSession, user_id: int) -> User:
        user = await self.repo.get_with_profile_and_orders(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return user

    async def get_user_by_email(self, db: AsyncSession, user_email: str) -> User:
        user = await self.repo.get_by_email(db, user_email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        return user

    async def list_users(self, db: AsyncSession, limit: int = 50, offset: int = 0):
        return await self.repo.list(db, limit=limit, offset=offset)

    async def create_user(self, db: AsyncSession, data: UserCreate) -> User:
        existing = await self.repo.get_by_email(db, data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered",
            )
        user_create_data = data.model_dump()
        user_create_data["auth_key"] = ""
        user_create_data["created_by"] = 1
        user_create_data["updated_by"] = 1
        return await self.repo.create(db, user_create_data)

    async def update_user(self, db: AsyncSession, user_id: int, data: dict) -> User:
        user = await self.get_user(db, user_id)
        return await self.repo.update(db, user, data)

    async def delete_user(self, db: AsyncSession, user_id: int) -> None:
        user = await self.repo.get(db, user_id)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND, detail="User not found"
            )
        await self.repo.delete(db, user_id)
