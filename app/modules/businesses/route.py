from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .service import create_business
from .schema import BusinessRegister
from app.core.db import get_db

router = APIRouter(prefix='/businesses', tags=['Businesses'])


@router.post('/store')
def store_business(req: BusinessRegister, db: Session = Depends(get_db)):
    return create_business(req, db)
