from fastapi import FastAPI # type: ignore
from fastapi.middleware.cors import CORSMiddleware # type: ignore
from app.database import engine, Base, SessionLocal
from app.routes import auth, departments, courses, enrollments, grading
from app.models.models import User, Department, Course, FeeStructure, Assignment, Grade
from app.utils.auth import hash_password
import uuid

Base.metadata.create_all(bind=engine)

app = FastAPI(title="School Management System")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "https://school-management-system-sypq.vercel.app"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(departments.router)
app.include_router(courses.router)
app.include_router(enrollments.router)
app.include_router(grading.router)

@app.get("/")
def root():
    return {"message": "School Management System API"}

@app.get("/seed")
def seed_database():
    db = SessionLocal()
    try:
        if db.query(User).first():
            return {"message": "Database already seeded!"}
        
        admin = User(full_name="joan nyakundi", email="joan@gmail.com", password_hash=hash_password("admin123"), role="admin")
        student = User(full_name="brian kiriama", email="bryan@gmail.com", password_hash=hash_password("pass123"), role="student")
        db.add_all([admin, student])
        db.commit()
        
        cs_dept = Department(name="Computer Science", description="Study of computation, algorithms, and software development", faculty="Engineering")
        it_dept = Department(name="Information Technology", description="IT infrastructure and network management", faculty="Engineering")
        econ_dept = Department(name="Economics", description="Economic theory and financial analysis", faculty="Business")
        db.add_all([cs_dept, it_dept, econ_dept])
        db.commit()
        
        courses = [
            Course(title="Introduction to Python", code="CS101", description="Learn Python basics", credit_units=3, department_id=cs_dept.id),
            Course(title="Data Structures", code="CS201", description="Arrays, linked lists, trees, and graphs", credit_units=4, department_id=cs_dept.id),
            Course(title="Web Development", code="CS301", description="HTML, CSS, JavaScript, and frameworks", credit_units=3, department_id=cs_dept.id),
            Course(title="Database Systems", code="CS401", description="SQL, database design, and optimization", credit_units=4, department_id=cs_dept.id),
            Course(title="Network Security", code="IT301", description="Cybersecurity and network protection", credit_units=3, department_id=it_dept.id),
            Course(title="Cloud Computing", code="IT401", description="AWS, Azure, and cloud infrastructure", credit_units=3, department_id=it_dept.id),
            Course(title="Financial Accounting", code="BUS201", description="Financial statements and reporting", credit_units=3, department_id=econ_dept.id),
            Course(title="Marketing Management", code="BUS301", description="Marketing strategies and consumer behavior", credit_units=3, department_id=econ_dept.id),
        ]
        db.add_all(courses)
        db.commit()
        
        return {"message": "Database seeded successfully!", "users": 2, "departments": 3, "courses": 8}
    except Exception as e:
        db.rollback()
        return {"error": str(e)}
    finally:
        db.close()
