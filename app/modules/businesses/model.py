from app.core.db import Base
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime
from sqlalchemy import ForeignKey
from enum import Enum

class BusinessStatus(str, Enum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    PENDING = "pending"
    APPROVED = "approved"
    REJECTED = "rejected"


class BusinessType(str, Enum):
    CLOTHING_RETAIL = 'clothing_retail'
    ELECTRONICS_RETAIL = 'electronics_retail'


class Businesses(Base):
    __tablename__ = 'businesses'
    __table_args__ = {"schema": "public"}

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    schema_id: Mapped[int] = mapped_column(nullable=False, unique=True)
    name: Mapped[str] = mapped_column(nullable=False)
    business_type: Mapped[BusinessType] = mapped_column(nullable=False)
    shop_location: Mapped[str] = mapped_column(nullable=True)
    owner_id: Mapped[int | None] = mapped_column(ForeignKey("master_users.id"), nullable=True)
    subscription_start: Mapped[datetime] = mapped_column(nullable=True)
    subscription_end: Mapped[datetime] = mapped_column(nullable=True)
    status: Mapped[BusinessStatus] = mapped_column(nullable=False, default=BusinessStatus.PENDING)

    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    created_by: Mapped[str] = mapped_column(nullable=False, default='system')
    updated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by: Mapped[str] = mapped_column(nullable=False, default='system')
