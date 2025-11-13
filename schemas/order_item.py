from typing import Optional
from pydantic import BaseModel
from datetime import datetime

class OrderItemBase(BaseModel):
    product_id: int
    product_name: str
    quantity: int
    price: str


class OrderItemRead(OrderItemBase):
    id: int
    order_id: int
    traits: Optional[str] = None
    metadata_json: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    status: str

    class Config:
        from_attributes = True
