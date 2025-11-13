from typing import List, Optional
from pydantic import BaseModel
from datetime import date, datetime
from schemas.order_item import OrderItemRead


class OrderBase(BaseModel):
    user_id: int
    first_name: str
    last_name: str
    order_date: date
    amount: str


class OrderCreate(OrderBase):
    created_by: int
    updated_by: int
    site_id: int

    class Config:
        from_attributes = True


class OrderRead(OrderCreate):
    id: int
    items: List[OrderItemRead] = []
    metadata_json: Optional[dict] = None
    created_at: datetime
    updated_at: datetime
    order_status_id: int

    class Config:
        from_attributes = True
