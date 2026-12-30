from app.core.db import TenantBase
from sqlalchemy.orm import Mapped, mapped_column
from datetime import datetime

class Categories(TenantBase):
    __tablename__ = 'categories'
    __table_args__ = {"schema": "tenant"}

    id: Mapped[int] = mapped_column(primary_key=True, index=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    img_url: Mapped[str]  = mapped_column(nullable=True)
    description: Mapped[str]  = mapped_column(nullable=True)
    is_active: Mapped[bool] = mapped_column(nullable=False, default=True)

    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    created_by: Mapped[str] = mapped_column(nullable=False, default='system')
    updated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by: Mapped[str] = mapped_column(nullable=False, default='system')