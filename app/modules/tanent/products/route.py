from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.dependencies.tenant import get_tenant_db
from .model import Products
from app.core.security import authorize

router = APIRouter(prefix='/products', tags=['Products'])


@router.post("/store", description='Tenant user can create their own product')
def store_product():
    return 'create'

@router.get("/list")
def get_products(
    db: Session = Depends(get_tenant_db),
    current_user = Depends(authorize('2x202')),
):
    return db.query(Products).all()