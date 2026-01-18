from fastapi import APIRouter, Depends, HTTPException # type: ignore
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import AssignmentCreate, AssignmentUpdate, GradeCreate, GradeUpdate, AssignmentSubmissionCreate
from app.models.models import Assignment, Grade, AssignmentSubmission, User
from app.dependencies import get_current_user, require_admin
from datetime import datetime
import uuid

router = APIRouter(prefix="/grading", tags=["Grading"])

# Assignment routes
@router.get("/assignments")
def get_assignments(course_id: int = None, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    query = db.query(Assignment)
    if course_id:
        query = query.filter(Assignment.course_id == course_id)
    return query.all()

@router.post("/assignments", dependencies=[Depends(require_admin)])
def create_assignment(assignment: AssignmentCreate, db: Session = Depends(get_db)):
    new_assignment = Assignment(**assignment.dict())
    db.add(new_assignment)
    db.commit()
    db.refresh(new_assignment)
    return new_assignment

@router.put("/assignments/{id}", dependencies=[Depends(require_admin)])
def update_assignment(id: int, assignment: AssignmentUpdate, db: Session = Depends(get_db)):
    db_assignment = db.query(Assignment).filter(Assignment.id == id).first()
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    for key, value in assignment.dict(exclude_unset=True).items():
        setattr(db_assignment, key, value)
    db.commit()
    return db_assignment

@router.delete("/assignments/{id}", dependencies=[Depends(require_admin)])
def delete_assignment(id: int, db: Session = Depends(get_db)):
    db_assignment = db.query(Assignment).filter(Assignment.id == id).first()
    if not db_assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    db.delete(db_assignment)
    db.commit()
    return {"message": "Assignment deleted"}

# Submission routes
@router.post("/submissions")
def submit_assignment(submission: AssignmentSubmissionCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    assignment = db.query(Assignment).filter(Assignment.id == submission.assignment_id).first()
    if not assignment:
        raise HTTPException(status_code=404, detail="Assignment not found")
    
    is_late = datetime.utcnow() > assignment.due_date
    new_submission = AssignmentSubmission(
        assignment_id=submission.assignment_id,
        student_id=current_user.id,
        submission_text=submission.submission_text,
        file_path=submission.file_path,
        is_late=is_late
    )
    db.add(new_submission)
    db.commit()
    db.refresh(new_submission)
    return new_submission

@router.get("/submissions/me")
def get_my_submissions(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(AssignmentSubmission).filter(AssignmentSubmission.student_id == current_user.id).all()

# Grade routes
@router.post("/grades", dependencies=[Depends(require_admin)])
def create_grade(grade: GradeCreate, current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    new_grade = Grade(**grade.dict(), graded_by=current_user.id)
    db.add(new_grade)
    db.commit()
    db.refresh(new_grade)
    return new_grade

@router.get("/grades/student/{student_id}")
def get_student_grades(student_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    if current_user.role != "admin" and current_user.id != student_id:
        raise HTTPException(status_code=403, detail="Access denied")
    return db.query(Grade).filter(Grade.student_id == student_id).all()

@router.get("/grades/me")
def get_my_grades(current_user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return db.query(Grade).filter(Grade.student_id == current_user.id).all()

@router.put("/grades/{id}", dependencies=[Depends(require_admin)])
def update_grade(id: int, grade: GradeUpdate, db: Session = Depends(get_db)):
    db_grade = db.query(Grade).filter(Grade.id == id).first()
    if not db_grade:
        raise HTTPException(status_code=404, detail="Grade not found")
    for key, value in grade.dict(exclude_unset=True).items():
        setattr(db_grade, key, value)
    db.commit()
    return db_grade