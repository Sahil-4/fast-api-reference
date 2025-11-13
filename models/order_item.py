from sqlalchemy import Column, Integer, ForeignKey, String, Text, DateTime, func, Enum
from sqlalchemy.orm import relationship
from db.base import Base
from models.common_enums import StatusEnum
from utils.json_type import JSONText


class ShopOrderItem(Base):
    __tablename__ = "mod_shop_order_item"

    id = Column(Integer, primary_key=True)
    order_id = Column(
        Integer, ForeignKey("mod_shop_order.id"), nullable=False, index=True
    )
    product_id = Column(Integer, nullable=False)
    product_name = Column(String(255), nullable=False)
    cart_id = Column(Integer, nullable=True)
    quantity = Column(Integer, nullable=False)
    price = Column(String(255), nullable=False)
    traits = Column(Text, nullable=True)
    metadata_json = Column("metadata", JSONText, nullable=True)
    created_by = Column(Integer, nullable=False)
    updated_by = Column(Integer, nullable=False)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
    status = Column(Enum(StatusEnum), nullable=False, default=StatusEnum.active)

    order = relationship("ShopOrder", back_populates="items", lazy="selectin")
