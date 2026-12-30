from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import engine
from app.dependencies.active_business import get_active_business


def get_tenant_db(
    business=Depends(get_active_business)
):
    if business is None:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Business access required"
        )

    schema_name = f"business_{business.schema_id}"

    tenant_engine = engine.execution_options(
        schema_translate_map={
            "tenant": schema_name
        }
    )

    with Session(bind=tenant_engine) as db:
        yield db