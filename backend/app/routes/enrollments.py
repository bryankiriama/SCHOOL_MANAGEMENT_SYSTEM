from fastapi import APIRouter, Depends, HTTPException # type: ignore
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import EnrollmentCreate
from app.models.models import Enrollment, User
from app.dependencies import get_current_user

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("")
def enroll(enrollment: EnrollmentCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    existing = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == enrollment.course_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already enrolled")
    new_enrollment = Enrollment(
        student_id=current_user.id,
        course_id=enrollment.course_id,
        semester=enrollment.semester
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment

@router.get("/me")
def get_my_enrollments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Enrollment).filter(Enrollment.student_id == current_user.id).all()

@router.delete("/{id}")
def drop_course(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    enrollment = db.query(Enrollment).filter(
        Enrollment.id == id,
        Enrollment.student_id == current_user.id
    ).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    db.delete(enrollment)
    db.commit()
    return {"message": "Course dropped"}
