from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class TokenResponse(BaseModel):
    """Response schema for authentication tokens."""
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    role: str
    expires_in: int  # Seconds until expiration

class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class PasswordReset(BaseModel):
    email: EmailStr
    new_password: str

class DepartmentCreate(BaseModel):
    name: str
    description: Optional[str] = None
    faculty: Optional[str] = None

class DepartmentUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    faculty: Optional[str] = None

class CourseCreate(BaseModel):
    title: str
    code: str
    description: Optional[str] = None
    credit_units: int
    department_id: int

class CourseUpdate(BaseModel):
    title: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    credit_units: Optional[int] = None
    department_id: Optional[int] = None

class EnrollmentCreate(BaseModel):
    course_id: int
    semester: str
