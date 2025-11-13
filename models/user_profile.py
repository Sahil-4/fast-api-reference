from sqlalchemy import (
    Column,
    Integer,
    String,
    Enum,
    ForeignKey,
    Date,
    DateTime,
)
from sqlalchemy.orm import relationship
from datetime import datetime
from db.base import Base
from utils.json_type import JSONText


class UserProfile(Base):
    __tablename__ = "mod_user_profile"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(
        Integer,
        ForeignKey("mod_user.id", ondelete="SET NULL"),
        nullable=True,
    )
    first_name = Column(String(255), nullable=False)
    last_name = Column(String(255), nullable=False)
    gender = Column(Enum("male", "female"), nullable=True, default="male")
    date_of_birth = Column(Date, nullable=True)
    avatar = Column(Integer, nullable=True)
    ba_address = Column(String(255), nullable=True)
    ba_city = Column(String(255), nullable=True)
    ba_country = Column(String(255), nullable=True)
    ba_zip_code = Column(String(255), nullable=True)
    sa_address = Column(String(255), nullable=True)
    sa_city = Column(String(255), nullable=True)
    sa_country = Column(String(255), nullable=True)
    sa_zip_code = Column(String(255), nullable=True)
    phone = Column(String(255), nullable=True)
    newsletters = Column(Enum("yes", "no"), nullable=True, default="no")

    metadata_json = Column("metadata", JSONText, nullable=True)

    created_by = Column(Integer, nullable=False)
    updated_by = Column(Integer, nullable=False)
    created_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    updated_at = Column(DateTime, nullable=False, default=datetime.utcnow)
    status = Column(Enum("active", "inactive"), nullable=False, default="active")

    user = relationship("User", back_populates="profile")
