from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr

from app.models.user import UserRole


class UserBase(BaseModel):
    name: str
    lastname: str
    email: EmailStr
    job: Optional[str] = None
    job_experience: Optional[str] = None
    gender: Optional[str] = None
    favorite_algorithm: Optional[str] = None


class UserCreate(UserBase):
    password: str


class UserUpdate(BaseModel):
    job: Optional[str] = None
    job_experience: Optional[str] = None
    gender: Optional[str] = None
    favorite_algorithm: Optional[str] = None


class ModeratorCreate(BaseModel):
    name: str
    lastname: str
    email: EmailStr
    password: str
    job: str
    job_experience: str
    gender: str


class UserOut(BaseModel):
    id: int
    role: UserRole
    name: str
    lastname: str
    email: EmailStr
    job: Optional[str] = None
    job_experience: Optional[str] = None
    gender: Optional[str] = None
    favorite_algorithm: Optional[str] = None
    ap_points: int
    created_at: datetime

    class Config:
        from_attributes = True
