from pydantic import BaseModel, EmailStr # type: ignore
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

class AssignmentCreate(BaseModel):
    title: str
    description: Optional[str] = None
    course_id: int
    max_points: float
    due_date: datetime
    assignment_type: str

class AssignmentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    max_points: Optional[float] = None
    due_date: Optional[datetime] = None
    assignment_type: Optional[str] = None

class AssignmentSubmissionCreate(BaseModel):
    assignment_id: int
    submission_text: Optional[str] = None
    file_path: Optional[str] = None

class GradeCreate(BaseModel):
    student_id: int
    course_id: int
    assignment_id: Optional[int] = None
    points_earned: float
    max_points: float
    grade_type: str
    letter_grade: Optional[str] = None
    comments: Optional[str] = None

class GradeUpdate(BaseModel):
    points_earned: Optional[float] = None
    max_points: Optional[float] = None
    letter_grade: Optional[str] = None
    comments: Optional[str] = None
