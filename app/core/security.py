import os
import jwt
from jwt.exceptions import ExpiredSignatureError, InvalidTokenError
from pwdlib import PasswordHash
from google.oauth2 import id_token
from google.auth.transport import requests
from .config import settings
from datetime import timezone, datetime, timedelta

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

hasher = PasswordHash.recommended()
google_client_id = settings.GOOGLE_CLIENT_ID

# JWT token secret
SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

# password hashing
def hash_password(password: str):
    return hasher.hash(password)

# hashed password verifying
def verify_password(password: str, hashed_password: str):
    return hasher.verify(password, hashed_password)

# verifying google id token
def verify_google_id_token(token):
    try:
        id_info = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            google_client_id
        )

        return id_info
    
    except ValueError:
        return None

# Create access token
def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    to_encode.update({
        "exp": expire,
        "iat": datetime.now(timezone.utc)
    })

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# verify access token
def verify_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )
        return payload

    except ExpiredSignatureError:
        return None

    except InvalidTokenError:
        return None



def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    token = credentials.credentials

    payload = verify_access_token(token)

    if payload is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return payload


def authorize(*allowed_types):
    def checker(current_user = Depends(get_current_user)):
        if current_user.get('user_type') not in allowed_types:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Permission denied"
            )

        return current_user

    return checker
