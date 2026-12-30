from fastapi import Depends
from app.core.db import get_db
from sqlalchemy.orm import Session
from app.core.security import get_current_user
from .active_business import get_active_business

def get_tenant_db(
        db: Session = Depends(get_db), 
        current_user=Depends(get_current_user),
        has_user_active_business = Depends(get_active_business)
        ):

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