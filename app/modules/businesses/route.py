from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from .service import create_business, get_business_list, business_approve_service, business_rejected_service
from .schema import BusinessRegister
from app.core.db import get_db
from app.core.security import authorize

router = APIRouter(prefix='/businesses', tags=['Businesses'])


@router.post('/store')
def store_business(
    req: BusinessRegister, 
    db: Session = Depends(get_db)):
    return create_business(req, db)


@router.get('/list', description='List for superadmin')
def business_list( 
    page: int = Query(default=1, ge=1),
    limit: int = Query(default=10, ge=1, le=100),
    search: str | None = Query(default=None),
    current_user = Depends(authorize('1x101')), 
    db: Session = Depends(get_db)):
    return get_business_list( 
        db=db,
        page=page,
        limit=limit,
        search=search
        )


@router.get("/approved/{business_id}", description='Super admin can approve the business')
def business_approve(
    business_id: int, 
    current_user = Depends(authorize('1x101')), 
    db: Session = Depends(get_db)):
    return business_approve_service(business_id, db)


@router.get("/rejected/{business_id}", description='Super admin can reject the business')
def business_rejected(
    business_id: int, 
    current_user = Depends(authorize('1x101')), 
    db: Session = Depends(get_db)):
    return business_rejected_service(business_id, db)
