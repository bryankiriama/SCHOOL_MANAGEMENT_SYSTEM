from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import EnrollmentCreate, EnrollmentUpdate, EnrollmentResponse
from app.models.models import Enrollment, User, Course
from app.dependencies import get_current_user, require_admin

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("", response_model=EnrollmentResponse)
def enroll(enrollment: EnrollmentCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    # Check if course exists
    course = db.query(Course).filter(Course.id == enrollment.course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    
    # Check if already enrolled
    existing = db.query(Enrollment).filter(
        Enrollment.student_id == current_user.id,
        Enrollment.course_id == enrollment.course_id
    ).first()
    
    if existing:
        raise HTTPException(status_code=400, detail="Already enrolled in this course")
    
    new_enrollment = Enrollment(
        student_id=current_user.id,
        course_id=enrollment.course_id,
        semester=enrollment.semester,
        status=enrollment.status
    )
    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)
    return new_enrollment

@router.get("/me", response_model=list[EnrollmentResponse])
def get_my_enrollments(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Enrollment).filter(Enrollment.student_id == current_user.id).all()

@router.get("/{id}", response_model=EnrollmentResponse)
def get_enrollment(id: int, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    enrollment = db.query(Enrollment).filter(Enrollment.id == id).first()
    
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    
    # Students can only view their own enrollments
    if current_user.role != "admin" and enrollment.student_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to view this enrollment")
    
    return enrollment

@router.put("/{id}", response_model=EnrollmentResponse)
def update_enrollment_status(
    id: int, 
    update_data: EnrollmentUpdate, 
    current_user: User = Depends(get_current_user), 
    db: Session = Depends(get_db)
):
    enrollment = db.query(Enrollment).filter(Enrollment.id == id).first()
    
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")
    
    # Students can only update their own enrollments (status only)
    if current_user.role != "admin" and enrollment.student_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this enrollment")
    
    update_dict = update_data.dict(exclude_unset=True)
    
    for key, value in update_dict.items():
        setattr(enrollment, key, value)
    
    db.commit()
    db.refresh(enrollment)
    return enrollment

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
    return {"message": "Course dropped successfully"}

# Admin-only endpoints
@router.get("/all", response_model=list[EnrollmentResponse], dependencies=[Depends(require_admin)])
def get_all_enrollments(db: Session = Depends(get_db)):
    return db.query(Enrollment).all()

