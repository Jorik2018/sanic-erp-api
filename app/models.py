# app/models.py
from typing import Optional
from pydantic import BaseModel, Field, EmailStr


class PersonCreate(BaseModel):
    name: str = Field(min_length=1, max_length=120)
    age: int = Field(ge=0, le=130)
    email: EmailStr


class PersonUpdate(BaseModel):
    name: Optional[str] = Field(default=None, min_length=1, max_length=120)
    age: Optional[int] = Field(default=None, ge=0, le=130)
    email: Optional[EmailStr] = None


class PersonResponse(BaseModel):
    id: str
    name: str
    age: int
    email: str
