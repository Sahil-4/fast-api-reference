from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from models.order import ShopOrder
from models.user import User
from repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    def __init__(self):
        super().__init__(User)

    async def get_by_email(self, db: AsyncSession, user_email: str) -> User | None:
        q = select(User).where(User.email == user_email)
        result = await db.execute(q)
        return result.scalars().first()

    async def get_with_profile_and_orders(
        self, db: AsyncSession, user_id: int
    ) -> User | None:
        q = (
            select(User)
            .options(
                selectinload(User.profile),
                selectinload(User.orders).selectinload(ShopOrder.items),
            )
            .where(User.id == user_id)
        )
        result = await db.execute(q)
        return result.scalars().first()


user_repository = UserRepository()
