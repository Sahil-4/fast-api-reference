from repositories.base import BaseRepository
from models.order_item import ShopOrderItem


class OrderItemRepository(BaseRepository[ShopOrderItem]):
    def __init__(self):
        super().__init__(ShopOrderItem)


order_item_repository = OrderItemRepository()
