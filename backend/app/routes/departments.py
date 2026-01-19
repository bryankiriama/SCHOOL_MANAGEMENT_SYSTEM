from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import DepartmentCreate, DepartmentUpdate, DepartmentResponse
from app.models.models import Department
from app.dependencies import require_admin

router = APIRouter(prefix="/departments", tags=["Departments"])

@router.get("", response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):
    return db.query(Department).all()

@router.get("/{id}", response_model=DepartmentResponse)
def get_department(id: int, db: Session = Depends(get_db)):
    dept = db.query(Department).filter(Department.id == id).first()
    if not dept:
        raise HTTPException(status_code=404, detail="Department not found")
    return dept

@router.post("", response_model=DepartmentResponse, dependencies=[Depends(require_admin)])
def create_department(dept: DepartmentCreate, db: Session = Depends(get_db)):
    # Check if department with same name exists
    existing = db.query(Department).filter(Department.name == dept.name).first()
    if existing:
        raise HTTPException(status_code=400, detail="Department with this name already exists")
    
    new_dept = Department(**dept.dict())
    db.add(new_dept)
    db.commit()
    db.refresh(new_dept)
    return new_dept

@router.put("/{id}", response_model=DepartmentResponse, dependencies=[Depends(require_admin)])
def update_department(id: int, dept: DepartmentUpdate, db: Session = Depends(get_db)):
    db_dept = db.query(Department).filter(Department.id == id).first()
    
    if not db_dept:
        raise HTTPException(status_code=404, detail="Department not found")

    update_data = dept.dict(exclude_unset=True)
    
    # Check for duplicate name if name is being updated
    if "name" in update_data:
        existing = db.query(Department).filter(Department.name == update_data["name"]).first()
        if existing and existing.id != id:
            raise HTTPException(status_code=400, detail="Department with this name already exists")
    
    for key, value in update_data.items():
        setattr(db_dept, key, value)
    
    db.commit()
    db.refresh(db_dept)
    return db_dept

@router.delete("/{id}", dependencies=[Depends(require_admin)])
def delete_department(id: int, db: Session = Depends(get_db)):
    db_dept = db.query(Department).filter(Department.id == id).first()

    if not db_dept:
        raise HTTPException(status_code=404, detail="Department not found")
    
    db.delete(db_dept)
    db.commit()
    return {"message": "Department deleted successfully"}

