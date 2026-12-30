from pydantic import BaseModel, Field
from datetime import date

class CreateCategory(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    description: str = Field()
    img_url: str = Field()
    