from pydantic import BaseModel, EmailStr, Field
from datetime import date
from .model import BusinessType

class BusinessRegister(BaseModel):
    business_name: str = Field(..., min_length=1, max_length=50)
    business_type: BusinessType
    shop_location: str = Field()
    owner_name: str = Field()
    owner_email: str = Field()
    owner_phone: str = Field()
    owner_password: str = Field(..., min_length=8, max_length=128)
    
