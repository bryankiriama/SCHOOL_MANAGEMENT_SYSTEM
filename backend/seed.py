from app.database import SessionLocal
from app.models.models import User, Department, Course
from app.utils.auth import hash_password

def seed_database():
    db = SessionLocal()
    
    try:
        # Check if data already exists
        if db.query(User).first():
            print("Database already seeded!")
            return
        
        # Create users
        admin = User(
            full_name="joan nyakundi",
            email="joan@gmail.com",
            password_hash=hash_password("admin123"),
            role="admin"
        )
        student = User(
            full_name="brian kiriama",
            email="bryan@gmail.com",
            password_hash=hash_password("pass123"),
            role="student"
        )
        db.add(admin)
        db.add(student)
        db.commit()
        print("✓ Users created")
        
        # Create departments
        cs_dept = Department(
            name="Computer Science",
            description="Study of computation, algorithms, and software development",
            faculty="Engineering"
        )
        it_dept = Department(
            name="Information Technology",
            description="IT infrastructure and network management",
            faculty="Engineering"
        )
        econ_dept = Department(
            name="Economics",
            description="Economic theory and financial analysis",
            faculty="Business"
        )
        db.add_all([cs_dept, it_dept, econ_dept])
        db.commit()
        print("✓ Departments created")
        
        # Create courses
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
        print("✓ Courses created")
        
        print("\n✅ Database seeded successfully!")
        print("\nTest Credentials:")
        print("Admin: joan@gmail.com / admin123")
        print("Student: bryan@gmail.com / pass123")
        
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    seed_database()
