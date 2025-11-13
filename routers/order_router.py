from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession
from db.session import get_db
from services.order_service import OrderService
from repositories.order import OrderRepository
from repositories.order_item import OrderItemRepository
from schemas.order import OrderRead, OrderCreate
from schemas.order_item import OrderItemBase, OrderItemRead

router = APIRouter(prefix="/orders", tags=["orders"])

order_service = OrderService(OrderRepository(), OrderItemRepository())


@router.get("", response_model=list[OrderRead])
async def list_orders(
    limit: int = 50, offset: int = 0, db: AsyncSession = Depends(get_db)
):
    return await order_service.list_orders(limit, offset, db)


@router.get("/{order_id}", response_model=OrderRead)
async def get_order(order_id: int, db: AsyncSession = Depends(get_db)):
    return await order_service.get_order(order_id, db)


@router.get("/{order_id}/items", response_model=OrderRead)
async def get_order_details_by_id(order_id: int, db: AsyncSession = Depends(get_db)):
    return await order_service.get_order_details_by_id(order_id, db)


@router.post("", response_model=OrderCreate)
async def create_order(data: OrderCreate, db: AsyncSession = Depends(get_db)):
    return await order_service.create_order(data, db)


@router.post("/{order_id}", response_model=OrderItemRead)
async def create_order_item(
    order_id: int, data: OrderItemBase, db: AsyncSession = Depends(get_db)
):
    return await order_service.create_order_item(order_id, data, db)


@router.put("/{order_id}", response_model=OrderRead)
async def update_order(
    order_id: int, data: OrderRead, db: AsyncSession = Depends(get_db)
):
    return await order_service.update_order(order_id, data, db)


@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_order(order_id: int, db: AsyncSession = Depends(get_db)):
    return await order_service.delete_order(order_id, db)
