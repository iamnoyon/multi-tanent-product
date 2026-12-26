from pydantic import BaseModel, EmailStr, Field
from datetime import date

class BusinessRegister(BaseModel):
    business_name: str = Field(..., min_length=1, max_length=50)
    owner_name: str = Field()
    owner_email: str = Field()
    owner_password: str = Field()
    owner_dob: str = Field()
    
