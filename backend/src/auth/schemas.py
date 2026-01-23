from pydantic import BaseModel, EmailStr, Field
from typing import Literal


class RegisterIn(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=8)
    name: str = Field(..., min_length=1)
    gender: Literal["male", "female", "other", "prefer_not_to_say"]


class LoginIn(BaseModel):
    email: EmailStr
    password: str
    puzzle_id: str           # from /puzzle endpoint
    puzzle_answer: int       # user's numeric answer


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"