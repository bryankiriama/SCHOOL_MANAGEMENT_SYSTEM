from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CourseCreate, CourseUpdate, CourseResponse
from app.models.models import Course, Department
from app.dependencies import require_admin

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get("", response_model=list[CourseResponse])
def get_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()

@router.get("/{id}", response_model=CourseResponse)
def get_course(id: int, db: Session = Depends(get_db)):
    course = db.query(Course).filter(Course.id == id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course

@router.post("", response_model=CourseResponse, dependencies=[Depends(require_admin)])
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    # Check if department exists
    dept = db.query(Department).filter(Department.id == course.department_id).first()
    if not dept:
        raise HTTPException(status_code=400, detail="Department not found")
    
    # Check for duplicate course code
    existing = db.query(Course).filter(Course.code == course.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Course with this code already exists")
    
    new_course = Course(**course.dict())
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    return new_course

@router.put("/{id}", response_model=CourseResponse, dependencies=[Depends(require_admin)])
def update_course(id: int, course: CourseUpdate, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == id).first()

    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")

    update_data = course.dict(exclude_unset=True)
    
    # Check for duplicate code if code is being updated
    if "code" in update_data:
        existing = db.query(Course).filter(Course.code == update_data["code"]).first()
        if existing and existing.id != id:
            raise HTTPException(status_code=400, detail="Course with this code already exists")
    
    # Validate department if being updated
    if "department_id" in update_data:
        dept = db.query(Department).filter(Department.id == update_data["department_id"]).first()
        if not dept:
            raise HTTPException(status_code=400, detail="Department not found")
    
    for key, value in update_data.items():
        setattr(db_course, key, value)
    
    db.commit()
    db.refresh(db_course)
    return db_course

@router.delete("/{id}", dependencies=[Depends(require_admin)])
def delete_course(id: int, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == id).first()
    
    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    db.delete(db_course)
    db.commit()
    return {"message": "Course deleted successfully"}

