from app.core.config import settings
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session

# Database configuration
DB_URL = settings.DATABASE_URL

# Create the SQLAlchemy engine
engine = create_engine(DB_URL)

# Create a configured "Session" class
SessionLocal = sessionmaker(
    autoflush=False,
    autocommit=False,
    bind=engine
)

# Public / Master tables
Base = declarative_base()

# Business-specific tables
TenantBase = declarative_base()

# Dependency to get a database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

