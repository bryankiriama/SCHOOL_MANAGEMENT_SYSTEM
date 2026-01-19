"""
Pydantic schemas for request/response validation.
Defines data models for API requests and responses.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    admin = "admin"
    student = "student"
    teacher = "teacher"


class EnrollmentStatus(str, Enum):
    active = "active"
    completed = "completed"
    dropped = "dropped"


class TokenResponse(BaseModel):
    """Response schema for authentication tokens."""
    access_token: str
    refresh_token: Optional[str] = None
    token_type: str = "bearer"
    role: UserRole
    expires_in: int  # Seconds until expiration


class UserRegister(BaseModel):
    """Schema for user registration."""
    full_name: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.student


class UserLogin(BaseModel):
    """Schema for user login."""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """Schema for user response data."""
    id: int
    full_name: str
    email: str
    role: UserRole
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class PasswordReset(BaseModel):
    """Schema for password reset request."""
    email: EmailStr
    new_password: str


class DepartmentCreate(BaseModel):
    """Schema for creating a department."""
    name: str
    description: Optional[str] = None
    faculty: Optional[str] = None


class DepartmentUpdate(BaseModel):
    """Schema for updating a department."""
    name: Optional[str] = None
    description: Optional[str] = None
    faculty: Optional[str] = None


class DepartmentResponse(BaseModel):
    """Schema for department response data."""
    id: int
    name: str
    description: Optional[str]
    faculty: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class CourseCreate(BaseModel):
    """Schema for creating a course."""
    title: str
    code: str
    description: Optional[str] = None
    credit_units: int
    department_id: int


class CourseUpdate(BaseModel):
    """Schema for updating a course."""
    title: Optional[str] = None
    code: Optional[str] = None
    description: Optional[str] = None
    credit_units: Optional[int] = None
    department_id: Optional[int] = None


class CourseResponse(BaseModel):
    """Schema for course response data."""
    id: int
    title: str
    code: str
    description: Optional[str]
    credit_units: int
    department_id: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class EnrollmentCreate(BaseModel):
    """Schema for creating an enrollment."""
    course_id: int
    semester: str
    status: EnrollmentStatus = EnrollmentStatus.active


class EnrollmentUpdate(BaseModel):
    """Schema for updating an enrollment."""
    status: Optional[EnrollmentStatus] = None
    semester: Optional[str] = None


class EnrollmentResponse(BaseModel):
    """Schema for enrollment response data."""
    id: int
    student_id: int
    course_id: int
    semester: str
    status: EnrollmentStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
