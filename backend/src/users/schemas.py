from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Literal


class UserBase(BaseModel):
    email: EmailStr
    name: str
    gender: Literal["male", "female", "other", "prefer_not_to_say"]


class UserCreate(UserBase):
    password: str


class UserRead(UserBase):
    id: str
    role: Literal["student", "admin"] = "student"

    class Config:
        from_attributes = True


class UserUpdate(BaseModel):
    name: Optional[str] = None
    gender: Optional[Literal["male", "female", "other", "prefer_not_to_say"]] = None