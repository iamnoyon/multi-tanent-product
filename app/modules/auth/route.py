import logging
from fastapi import APIRouter, Depends
from .schema import UserRegister, UserGoogleLogin, UserLogin
from .service import user_register, user_google_login, user_email_login, user_info
from app.core.db import get_db
from sqlalchemy.orm import Session
from app.core.security import get_current_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

logger = logging.getLogger("Auth.Router")

@router.post("/register")
async def register(req: UserRegister, db: Session = Depends(get_db)):
    return await user_register(req, db)


@router.post("/login")
async def login(req: UserLogin, db: Session = Depends(get_db)):
    return await user_email_login(req, db)


@router.post("/google-login")
async def google_login(req: UserGoogleLogin, db: Session = Depends(get_db)):
    return await user_google_login(req, db)


@router.get("/me")
async def get_user(current_user: dict = Depends(get_current_user), db: Session = Depends(get_db)):
    return await user_info(current_user, db)