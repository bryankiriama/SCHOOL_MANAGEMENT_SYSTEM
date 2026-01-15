from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import DepartmentCreate, DepartmentUpdate
from app.models.models import Department
from app.dependencies import require_admin

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.get("")
def get_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@router.post("", dependencies=[Depends(require_admin)])
def create_department(dept: DepartmentCreate, db: Session = Depends(get_db)):
    new_dept = Department(**dept.dict())
    db.add(new_dept)
    db.commit()
    db.refresh(new_dept)
    return new_dept

@router.put("/{id}", dependencies=[Depends(require_admin)])
def update_department(id: int, dept: DepartmentUpdate, db: Session = Depends(get_db)):
    db_dept = db.query(Department).filter(Department.id == id).first()
    
    if not db_dept:
        raise HTTPException(status_code=404, detail="Department not found")
        
    for key, value in dept.dict(exclude_unset=True).items():
        setattr(db_dept, key, value)
    db.commit()
    return db_dept

@router.delete("/{id}", dependencies=[Depends(require_admin)])
def delete_department(id: int, db: Session = Depends(get_db)):
    db_dept = db.query(Department).filter(Department.id == id).first()

    if not db_dept:
        raise HTTPException(status_code=404, detail="Department not found")
    db.delete(db_dept)
    db.commit()
    return {"message": "Department deleted"}
