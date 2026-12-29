from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .service import create_business, get_business_list
from .schema import BusinessRegister
from app.core.db import get_db
from app.core.security import authorize

router = APIRouter(prefix='/businesses', tags=['Businesses'])


@router.post('/store')
def store_business(req: BusinessRegister, db: Session = Depends(get_db)):
    return create_business(req, db)


@router.get('/list', description='List for superadmin')
def business_list(current_user = Depends(authorize('1x101')), db: Session = Depends(get_db)):
    return get_business_list(db)
