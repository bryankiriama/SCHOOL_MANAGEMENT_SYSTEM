# School Management System

A full-stack web application for managing school courses, departments, and student enrollments.

## Team Members
- Raphael Njoroge
- Brian Kiriama
- Morris Thiongo
- Brandon Dikirr

## Features

- User authentication (JWT-based)
- Role-based access control (Student/Admin)
- Course management
- Department management
- Student enrollment system
- Password reset functionality

## Tech Stack

### Backend
- FastAPI
- SQLAlchemy (ORM)
- SQLite/PostgreSQL
- JWT Authentication
- Alembic (Migrations)

### Frontend
- React
- React Router
- Zustand (State Management)
- TailwindCSS
- Axios
- Vite

## Project Structure

```
SCHOOL_MANAGEMENT_SYSTEM/
├── backend/
│   ├── app/
│   │   ├── models/
│   │   ├── routes/
│   │   ├── utils/
│   │   ├── database.py
│   │   ├── schemas.py
│   │   ├── dependencies.py
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── store/
│   │   ├── utils/
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm or yarn

### Backend Setup

1. Navigate to backend directory:
```bash
cd backend
```

2. Create virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
Create a `.env` file in the backend directory:
```
DATABASE_URL=sqlite:///./school.db
SECRET_KEY=your-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

5. Run the server:
```bash
uvicorn app.main:app --reload
```

Backend will run on `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

### Frontend Setup

1. Navigate to frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

Frontend will run on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /auth/register` - Register new user
- `POST /auth/login` - Login user
- `PATCH /auth/reset-password` - Reset password

### Departments (Admin only)
- `GET /departments` - Get all departments
- `POST /departments` - Create department
- `PUT /departments/{id}` - Update department
- `DELETE /departments/{id}` - Delete department

### Courses (Admin only for create/update/delete)
- `GET /courses` - Get all courses
- `POST /courses` - Create course
- `PUT /courses/{id}` - Update course
- `DELETE /courses/{id}` - Delete course

### Enrollments (Protected)
- `POST /enrollments` - Enroll in course
- `GET /enrollments/me` - Get my enrollments
- `DELETE /enrollments/{id}` - Drop course

## Database Models

### User
- id, full_name, email, password_hash, role, created_at

### Department
- id, name, description, faculty, created_at

### Course
- id, title, code, description, credit_units, department_id, created_at

### Enrollment
- id, student_id, course_id, semester, status, created_at

## Relationships
- Department → Courses (One-to-Many)
- Students ↔ Courses (Many-to-Many via Enrollment)

## Frontend Routes

### Public Routes
- `/login` - Login page
- `/register` - Registration page
- `/forgot-password` - Password reset page

### Protected Routes
- `/dashboard` - Main dashboard
- `/courses` - View all courses
- `/my-courses` - View enrolled courses
- `/profile` - User profile
- `/admin/courses` - Manage courses (Admin only)
- `/admin/departments` - Manage departments (Admin only)

## Test Credentials

### Student Account
- Email: bryan@gmail.com
- Password: pass123

### Admin Account
- Email: joan@gmail.com
- Password: admin123

## Deployment

### Backend (Render)
1. Create new Web Service on Render
2. Connect GitHub repository
3. Set build command: `pip install -r requirements.txt`
4. Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
5. Add environment variables

### Frontend (Vercel)
1. Import project from GitHub
2. Set framework preset to Vite
3. Deploy

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request
