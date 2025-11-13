from sqlalchemy import Column, Integer, String, DateTime, Enum, func
from sqlalchemy.orm import relationship
from db.base import Base
from models.common_enums import StatusEnum
from utils.json_type import JSONText


class User(Base):
    __tablename__ = "mod_user"

    id = Column(Integer, primary_key=True)
    email = Column(String(255), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    auth_key = Column(String(255), nullable=False)
    password_reset_token = Column(String(255), unique=True, nullable=True)
    access_token = Column(String(255), unique=True, nullable=True)
    role_id = Column(Integer, nullable=False)
    site_id = Column(Integer, nullable=False)
    # map DB column named `metadata` -> attribute `metadata_json` to avoid name collision
    metadata_json = Column("metadata", JSONText, nullable=True)
    created_by = Column(Integer, nullable=False)
    updated_by = Column(Integer, nullable=False)
    created_at = Column(DateTime, nullable=False, default=func.now())
    updated_at = Column(
        DateTime, nullable=False, default=func.now(), onupdate=func.now()
    )
    status = Column(Enum(StatusEnum), nullable=False, default=StatusEnum.active)

    # relationships
    profile = relationship(
        "UserProfile",
        uselist=False,
        back_populates="user",
        lazy="selectin",
        passive_deletes=True,
    )
    orders = relationship("ShopOrder", back_populates="user", lazy="selectin")
