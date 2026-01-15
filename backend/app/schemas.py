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
    role: str
    expires_in: int  # Seconds until expiration

class UserRegister(BaseModel):
    full_name: str
    email: EmailStr
    password: str
    role: UserRole = UserRole.student


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    role: UserRole
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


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


class DepartmentResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    faculty: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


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
    

class CourseResponse(BaseModel):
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
    course_id: int
    semester: str
    status: EnrollmentStatus = EnrollmentStatus.active


class EnrollmentUpdate(BaseModel):
    status: Optional[EnrollmentStatus] = None
    semester: Optional[str] = None


class EnrollmentResponse(BaseModel):
    id: int
    student_id: int
    course_id: int
    semester: str
    status: EnrollmentStatus
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    role: UserRole

