from app.core.config import settings
from sqlalchemy import create_engine
from fastapi import Depends
from sqlalchemy.orm import sessionmaker, declarative_base, Session

from app.core.security import get_current_user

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


def get_tenant_db(db: Session = Depends(get_db), current_user=Depends(get_current_user)):

    schema_name = f"business_{current_user['business_id']}" 

    connection = db.connection(
        execution_options={
            "schema_translate_map": {
                "tenant": schema_name
            }
        }
    )
    print(f"Connected tenant schema: {schema_name}")
    return db