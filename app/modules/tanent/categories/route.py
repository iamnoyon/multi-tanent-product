from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.dependencies.tenant import get_tenant_db
from app.core.security import authorize
from .service import create_category, category_list_service
from .schema import CreateCategory

router = APIRouter(prefix='/categories', tags=['Categories'])

@router.post("/store", description="Category store by tenant user")
def store_category(
    req: CreateCategory,
    current_user = Depends(authorize("2x202")),
    db: Session = Depends(get_tenant_db),
):
    return create_category(req, current_user, db)


@router.get("/list", description="Get all the categories for tenant user")
def get_categories(
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    db: Session = Depends(get_tenant_db),
    current_user = Depends(authorize("2x202"))
    ):
    return category_list_service(db)
