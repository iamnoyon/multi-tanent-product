from sqlalchemy.orm import Mapped, mapped_column
from app.core.db import Base
from datetime import date, datetime, date

class MasterUser(Base):
    __tablename__ = "master_users"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(unique=True, nullable=False)
    phone: Mapped[str] = mapped_column(nullable=False)
    password: Mapped[str] = mapped_column(nullable=True)
    user_type: Mapped[str] = mapped_column(nullable=True) # Added new column 23/12/2026
    auth_provider: Mapped[str] = mapped_column(nullable=True)
    is_email_verified: Mapped[bool] = mapped_column(default=False)
    is_active: Mapped[bool] = mapped_column(default=False)
    created_at: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    created_by: Mapped[str] = mapped_column(nullable=False, default='system')
    updated_at: Mapped[datetime] = mapped_column(default=datetime.utcnow, onupdate=datetime.utcnow)
    updated_by: Mapped[str] = mapped_column(nullable=False, default='system')