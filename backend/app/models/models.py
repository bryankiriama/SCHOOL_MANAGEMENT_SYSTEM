from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float, Boolean, Text
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    role = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    enrollments = relationship("Enrollment", back_populates="student")
    payments = relationship("Payment", back_populates="student")
    assignments_submitted = relationship("AssignmentSubmission", back_populates="student")
    grades = relationship("Grade", back_populates="student")

class Department(Base):
    __tablename__ = "departments"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    description = Column(String)
    faculty = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    courses = relationship("Course", back_populates="department")

class Course(Base):
    __tablename__ = "courses"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    code = Column(String, unique=True, nullable=False)
    description = Column(String)
    credit_units = Column(Integer)
    department_id = Column(Integer, ForeignKey("departments.id"))
    instructor_id = Column(Integer, ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    department = relationship("Department", back_populates="courses")
    instructor = relationship("User", foreign_keys=[instructor_id])
    enrollments = relationship("Enrollment", back_populates="course")
    assignments = relationship("Assignment", back_populates="course")
    grades = relationship("Grade", back_populates="course")

class Enrollment(Base):
    __tablename__ = "enrollments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    semester = Column(String)
    status = Column(String, default="active")
    created_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("User", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")

class Assignment(Base):
    __tablename__ = "assignments"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(Text)
    course_id = Column(Integer, ForeignKey("courses.id"))
    max_points = Column(Float, nullable=False)
    due_date = Column(DateTime, nullable=False)
    assignment_type = Column(String, nullable=False)  # "homework", "quiz", "exam", "project"
    created_at = Column(DateTime, default=datetime.utcnow)
    
    course = relationship("Course", back_populates="assignments")
    submissions = relationship("AssignmentSubmission", back_populates="assignment")

class AssignmentSubmission(Base):
    __tablename__ = "assignment_submissions"
    
    id = Column(Integer, primary_key=True, index=True)
    assignment_id = Column(Integer, ForeignKey("assignments.id"))
    student_id = Column(Integer, ForeignKey("users.id"))
    submission_text = Column(Text)
    file_path = Column(String, nullable=True)
    submitted_at = Column(DateTime, default=datetime.utcnow)
    is_late = Column(Boolean, default=False)
    
    assignment = relationship("Assignment", back_populates="submissions")
    student = relationship("User", back_populates="assignments_submitted")

class Grade(Base):
    __tablename__ = "grades"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    course_id = Column(Integer, ForeignKey("courses.id"))
    assignment_id = Column(Integer, ForeignKey("assignments.id"), nullable=True)
    points_earned = Column(Float, nullable=False)
    max_points = Column(Float, nullable=False)
    grade_type = Column(String, nullable=False)  # "assignment", "midterm", "final", "overall"
    letter_grade = Column(String, nullable=True)  # "A", "B", "C", "D", "F"
    comments = Column(Text, nullable=True)
    graded_by = Column(Integer, ForeignKey("users.id"))
    graded_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("User", back_populates="grades", foreign_keys=[student_id])
    course = relationship("Course", back_populates="grades")
    assignment = relationship("Assignment")
    grader = relationship("User", foreign_keys=[graded_by])

class FeeStructure(Base):
    __tablename__ = "fee_structures"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    amount = Column(Float, nullable=False)
    fee_type = Column(String, nullable=False)
    department_id = Column(Integer, ForeignKey("departments.id"), nullable=True)
    semester = Column(String, nullable=False)
    is_mandatory = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    department = relationship("Department")
    payments = relationship("Payment", back_populates="fee_structure")

class Payment(Base):
    __tablename__ = "payments"
    
    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("users.id"))
    fee_structure_id = Column(Integer, ForeignKey("fee_structures.id"))
    amount_paid = Column(Float, nullable=False)
    payment_method = Column(String, nullable=False)
    transaction_id = Column(String, unique=True, nullable=True)
    payment_date = Column(DateTime, default=datetime.utcnow)
    status = Column(String, default="completed")
    receipt_number = Column(String, unique=True, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    student = relationship("User", back_populates="payments")
    fee_structure = relationship("FeeStructure", back_populates="payments")
