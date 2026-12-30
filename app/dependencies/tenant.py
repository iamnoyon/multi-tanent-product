import logging
from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.db import get_db
from app.modules.businesses.model import Businesses
from .active_business import get_active_business

logger = logging.getLogger('Dependency.Tenant')

def get_tenant_db(
    db: Session = Depends(get_db),
    business: Businesses = Depends(get_active_business),
):
    if not business:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Business access denied"
        )

    schema_name = f"business_{business.schema_id}"

    db.connection().execution_options(
        schema_translate_map={
            "tenant": schema_name
        }
    )
    logger.info(f'Connected tenant schema: {schema_name}')

    return db