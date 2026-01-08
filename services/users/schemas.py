from pydantic import BaseModel, EmailStr,Field
from typing import Optional


class UserBase(BaseModel):
    username: str
    email: EmailStr
    is_active: Optional[bool] = True


class UserCreate(UserBase):
    password: str=Field(..., min_length=4, max_length=16)


class UserUpdate(BaseModel):
    username: Optional[str] = None
    email: Optional[EmailStr] = None
    is_active: Optional[bool] = None
    password: Optional[str] = None


class UserResponse(UserBase):
    username: str
    email: EmailStr

    model_config = {
        "from_attributes": True  
    }  
