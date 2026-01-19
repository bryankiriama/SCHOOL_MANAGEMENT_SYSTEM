from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import User, Department, Course
from app.utils.auth import hash_password

router = APIRouter(prefix="/seed", tags=["Seed Data"])

@router.post("/users")
def seed_users(db: Session = Depends(get_db)):
    # Check if users already exist
    existing = db.query(User).first()
    if existing:
        return {"message": "Users already exist"}
    
    # Create test users
    users = [
        User(
            full_name="Bryan Student",
            email="bryan@gmail.com",
            password_hash=hash_password("pass123"),
            role="student"
        ),
        User(
            full_name="Joan Admin",
            email="joan@gmail.com",
            password_hash=hash_password("admin123"),
            role="admin"
        )
    ]
    
    for user in users:
        db.add(user)
    
    db.commit()
    return {"message": "Test users created successfully"}