import logging
from fastapi import HTTPException, status
from app.modules.user.model import MasterUser
from app.modules.businesses.model import Businesses
from sqlalchemy.orm import Session, defer
from app.core.security import (
    hash_password, 
    verify_password, 
    verify_google_id_token,
    create_access_token,
)

# create logger
logger = logging.getLogger("Auth.Service")

# user register service
async def user_register(req, db: Session):
    user = db.query(MasterUser).filter(MasterUser.email == req.email).first()

    if user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="User with this email already exists."
        )

    
    new_user = MasterUser(
        name=req.name,
        email=req.email,
        password=hash_password(req.password),  # Hash the password before storing it
        dob=req.dob,
        auth_provider="email",
        is_email_verified=False,
        is_active=True,
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    logger.info(f"New user registered: {new_user.email}")
    return new_user



# User email/password login
async def user_email_login(req, db: Session):
    user = db.query(MasterUser).filter(MasterUser.email == req.email).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found!"
        )

    if user.auth_provider == "google":
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Please log in with Google."
        )

    is_pass_match = verify_password(req.password, user.password)

    if not is_pass_match:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail='User password not match!'
        )

    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account is inactive. Please contact the administrator."
        )

    business = (db.query(Businesses.schema_id, Businesses.business_type)
                .filter(Businesses.owner_id == user.id)
                .first())
    
    if not business and user.user_type != '1x101':
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Business not found."
        )
    
    sub = {
        "id": user.id,
        "email": user.email,
        "user_type": user.user_type,
        "business_id": business.schema_id if business else None,
        "business_type": business.business_type if business else None,
    }

    token = create_access_token(sub)

    user_data = {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "phone": user.phone,
        "auth_provider": user.auth_provider,
        "is_email_verified": user.is_email_verified,
        "status": user.is_active
    }
    logger.info(f"User loggedIn by: {user.email}")

    return{
        "success": True,
        "status_code": 200,
        "message": "User logged in successfull!",
        "data": user_data,
        "access_token": token
    }
    


# Google login
async def user_google_login(req, db):
    google_user = verify_google_id_token(req.google_id_token)
    token = ''

    email = google_user.get("email")
    name = google_user.get("name")
    google_id = google_user.get("sub")

    if not email or not google_user.get("email_verified"):
        raise HTTPException(
            status_code=400,
            detail="Google email is not verified"
        )

    # Check if the user already exists
    existing_user = db.query(MasterUser).filter(MasterUser.email == email).first()

    if not existing_user:
        new_user = MasterUser(
            name=name,
            email=email,
            password=None,
            dob=None,
            auth_provider="google",
            is_email_verified=True,
            is_active=True,
        )
            
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        sub = {
            "id": new_user.id,
            "email": new_user.email
        }
            
        token = create_access_token(sub)
        
        user_data = {
            "id": new_user.id,
            "name": new_user.name,
            "email": new_user.email,
            "dob": new_user.dob,
            "auth_provider": new_user.auth_provider,
            "is_email_verified": new_user.is_email_verified,
            "status": new_user.is_active
        }

        logger.info(f"User loggedIn by: {new_user.email}")

        return{
                "success": True,
                "status_code": 200,
                "message": "User logged in successfull!",
                "data": user_data,
                "access_token": token
            }

    # if user exist then create token with existing user data then send
    sub = {
        "id": existing_user.id,
        "email": existing_user.email
    }
    
    token = create_access_token(sub)

    user_data = {
        "id": existing_user.id,
        "name": existing_user.name,
        "email": existing_user.email,
        "dob": existing_user.dob,
        "auth_provider": existing_user.auth_provider,
        "is_email_verified": existing_user.is_email_verified,
        "status": existing_user.is_active
    }

    logger.info(f"User loggedIn by: {new_user.email}")
    
    return{
        "success": True,
        "status_code": 200,
        "message": "User logged in successfull!",
        "data": user_data,
        "access_token": token
    }




async def user_info(sub, db: Session):
    user_email = sub['email']

    user = db.query(MasterUser).options(defer(MasterUser.password)).filter(MasterUser.email == user_email).first()
    user_id = user.id if user else None


    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail='User own information not found!'
        )

    # get business info
    business = db.query(Businesses).filter(Businesses.owner_id == user_id).first()

    logger.info(f"Get user info by: {user.email}")

    return {
        "success": True,
        "status_code": 200,
        "message": "User information retrieved successfully!",
        "data": {
            "user": user,
            "business": business if business else None
    }
}
