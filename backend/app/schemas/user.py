from pydantic import BaseModel, EmailStr, ConfigDict, field_validator
from datetime import datetime
from typing import Optional
from enum import Enum

class UserRole(str, Enum):
    employee = "employee"
    admin = "admin"

class UserBase(BaseModel):
    name: str
    email: EmailStr
    department: Optional[str] = None
    role: UserRole = UserRole.employee

class UserCreate(UserBase):
    password: str
    
    @field_validator('password')
    @classmethod
    def validate_password_length(cls, v):
        if len(v.encode('utf-8')) > 72:
            raise ValueError('Password cannot be longer than 72 bytes')
        if len(v) < 1:
            raise ValueError('Password cannot be empty')
        return v

class UserLogin(BaseModel):
    email: EmailStr
    password: str
    
    @field_validator('password')
    @classmethod
    def validate_password_length(cls, v):
        if len(v.encode('utf-8')) > 72:
            raise ValueError('Password cannot be longer than 72 bytes')
        return v

class UserResponse(UserBase):
    model_config = ConfigDict(from_attributes=True)
    
    id: int
    joined_at: datetime

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None