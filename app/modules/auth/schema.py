from pydantic import BaseModel, EmailStr, Field
from datetime import date

class UserRegister(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)
    dob: date = Field(None)


class UserGoogleLogin(BaseModel):
    google_id_token: str = Field(None)


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8, max_length=128)