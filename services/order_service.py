from sqlalchemy.ext.asyncio import AsyncSession
from repositories.order import OrderRepository
from repositories.order_item import OrderItemRepository
from schemas.order import OrderRead, OrderCreate
from schemas.order_item import OrderItemBase


class OrderService:
    """"""

    def __init__(
        self, repo_order: OrderRepository, repo_order_item: OrderItemRepository
    ):
        self.repo_order = repo_order
        self.repo_order_item = repo_order_item

    async def list_orders(self, limit: int, offset: int, db: AsyncSession):
        return await self.repo_order.list(db, limit=limit, offset=offset)

    async def get_order(self, order_id: int, db: AsyncSession):
        return await self.repo_order.get(db, order_id)

    async def get_order_details_by_id(self, order_id: int, db: AsyncSession):
        return await self.repo_order.get_with_items(db, order_id)

    async def create_order(self, data: OrderCreate, db: AsyncSession):
        order_create_data = data.model_dump()
        order_create_data["order_status_id"] = 1
        return await self.repo_order.create(db, order_create_data)

    async def create_order_item(
        self, order_id: int, data: OrderItemBase, db: AsyncSession
    ):
        order_create_data = data.model_dump()
        order_create_data["order_id"] = order_id
        order_create_data["created_by"] = 1
        order_create_data["updated_by"] = 1
        return await self.repo_order_item.create(db, order_create_data)

    async def update_order(self, order_id: int, data: OrderRead, db: AsyncSession):
        order = await self.repo_order.get(db, order_id)
        return await self.repo_order.update(db, order, data.model_dump())

    async def delete_order(self, order_id: int, db: AsyncSession):
        order = await self.repo_order.get_with_items(db, order_id)
        if order:
            for item in order.items:
                await self.repo_order_item.delete(db, item.id)

        await self.repo_order.delete(db, order_id)
