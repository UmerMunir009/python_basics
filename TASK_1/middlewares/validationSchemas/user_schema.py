from pydantic import BaseModel, EmailStr, validator
from uuid import UUID
from datetime import datetime
from typing import Optional

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str

    @validator("name")
    def name_not_empty(cls, v):
        if not v or not v.strip():
            raise ValueError("Name is required")
        if len(v) < 4:
            raise ValueError("Name should be minimum of 4 characters")
        return v

    @validator("email")
    def email_not_empty(cls, v):
        if not v:
            raise ValueError("Email is required")
        return v

    @validator("password")
    def password_not_empty(cls, v):
        if not v:
            raise ValueError("Password is required")
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters")
        if len(v) > 72:
           raise ValueError("Password cannot be longer than 72 bytes")
        return v


class UserData(BaseModel):
    id: UUID
    name: str
    email: EmailStr
    created: datetime
    updated: datetime


class RegisterResponse(BaseModel):
    status: int
    message: str
    data: UserData


class UserLogin(BaseModel):
    email: EmailStr
    password: str

    @validator("email")
    def email_not_empty(cls, v):
        if not v:
            raise ValueError("Email is required")
        return v

    @validator("password")
    def password_not_empty(cls, v):
        if not v:
            raise ValueError("Password is required")
        if len(v) < 6:
            raise ValueError("Password must be at least 6 characters")
        if len(v) > 72:
           raise ValueError("Password cannot be longer than 72 bytes")
        return v

class LoginResponse(BaseModel):
    status: int
    message: str
    data: UserData
    access_token:str

