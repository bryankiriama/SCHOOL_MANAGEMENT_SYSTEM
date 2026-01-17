from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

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

class FeeStructureCreate(BaseModel):
    name: str
    amount: float
    fee_type: str
    department_id: Optional[int] = None
    semester: str
    is_mandatory: bool = True

class FeeStructureUpdate(BaseModel):
    name: Optional[str] = None
    amount: Optional[float] = None
    fee_type: Optional[str] = None
    department_id: Optional[int] = None
    semester: Optional[str] = None
    is_mandatory: Optional[bool] = None

class PaymentCreate(BaseModel):
    fee_structure_id: int
    amount_paid: float
    payment_method: str
    transaction_id: Optional[str] = None
