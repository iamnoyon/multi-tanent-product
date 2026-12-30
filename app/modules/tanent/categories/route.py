from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies.tenant import get_tenant_db
from app.core.security import authorize

router = APIRouter(prefix='/categories', tags=['Categories'])

@router.get("/list", description="Get all the categories for tenant user")
def get_categories(
    db: Session = Depends(get_tenant_db),
    current_user = Depends(authorize("2x202"))
    ):
    return 'hi'
