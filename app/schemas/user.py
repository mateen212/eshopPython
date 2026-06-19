from typing import Optional
from pydantic import EmailStr
from .base import BaseSchema

class UserCreate(BaseSchema):
    username: str
    email: EmailStr
    password: str
    full_name: Optional[str] = None
    phone: Optional[str] = None

class UserRead(BaseSchema):
    id: int
    username: str
    email: EmailStr
    full_name: Optional[str] = None
    phone: Optional[str] = None
