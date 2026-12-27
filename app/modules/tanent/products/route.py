from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.db import get_tenant_db
from .model import Products

router = APIRouter()

@router.get("/products")
def get_products(
    db: Session = Depends(get_tenant_db)
):
    return db.query(Products).all()