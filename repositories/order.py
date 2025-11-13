from sqlalchemy import select
from sqlalchemy.orm import selectinload
from sqlalchemy.ext.asyncio import AsyncSession
from repositories.base import BaseRepository
from models.order import ShopOrder


class OrderRepository(BaseRepository[ShopOrder]):
    def __init__(self):
        super().__init__(ShopOrder)

    async def get_with_items(self, db: AsyncSession, order_id: int):
        q = (
            select(ShopOrder)
            .options(selectinload(ShopOrder.items))
            .where(ShopOrder.id == order_id)
        )
        result = await db.execute(q)
        return result.scalars().first()


order_repository = OrderRepository()
