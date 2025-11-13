from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Date,
    DateTime,
    func,
    Enum,
)
from sqlalchemy.orm import relationship
from db.base import Base
from models.common_enums import StatusEnum
from models.order_item import ShopOrderItem
from utils.json_type import JSONText


class ShopOrder(Base):
    __tablename__ = "mod_shop_order"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("mod_user.id"), nullable=False, index=True)
    first_name = Column(String(255), nullable=False)
    last_name = Column(String(255), nullable=False)
    order_status_id = Column(Integer, nullable=False)
    voucher_id = Column(Integer, nullable=True)
    amount = Column(String(255), nullable=False)
    exchange_rate = Column(String(255), nullable=False, default="1.00")
    invoice_number = Column(String(255), nullable=True)
    credit_note_number = Column(String(255), nullable=True)
    session_id = Column(String(255), nullable=True)
    order_date = Column(Date, nullable=False)
    site_id = Column(Integer, nullable=False)
    metadata_json = Column("metadata", JSONText, nullable=True)
    created_by = Column(Integer, nullable=False)
    updated_by = Column(Integer, nullable=False)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(DateTime, nullable=False, default=func.now(), onupdate=func.now())
    status = Column(Enum(StatusEnum), nullable=False, default=StatusEnum.active)

    user = relationship("User", back_populates="orders", lazy="selectin")
    items = relationship("ShopOrderItem", back_populates="order", lazy="selectin", cascade="all, delete-orphan")
