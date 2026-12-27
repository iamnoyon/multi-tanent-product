from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_tenant_db
from .model import Products
from app.core.security import authorize

router = APIRouter()

@router.get("/products")
def get_products(
    current_user = Depends(authorize('1x101', '2x202')),
    db: Session = Depends(get_tenant_db)
):
    return db.query(Products).all()