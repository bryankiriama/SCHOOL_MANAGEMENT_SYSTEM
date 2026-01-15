from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CourseCreate, CourseUpdate
from app.models.models import Course
from app.dependencies import require_admin

router = APIRouter(prefix="/courses", tags=["Courses"])

@router.get("")
def get_courses(db: Session = Depends(get_db)):
    return db.query(Course).all()

@router.post("", dependencies=[Depends(require_admin)])
def create_course(course: CourseCreate, db: Session = Depends(get_db)):
    new_course = Course(**course.dict())
    db.add(new_course)
    db.commit()
    db.refresh(new_course)
    
    return new_course

@router.put("/{id}", dependencies=[Depends(require_admin)])
def update_course(id: int, course: CourseUpdate, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == id).first()

    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    for key, value in course.dict(exclude_unset=True).items():
        setattr(db_course, key, value)

    db.commit()

    return db_course

@router.delete("/{id}", dependencies=[Depends(require_admin)])
def delete_course(id: int, db: Session = Depends(get_db)):
    db_course = db.query(Course).filter(Course.id == id).first()

    if not db_course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    db.delete(db_course)
    db.commit()

    return {"message": "Course deleted"}
