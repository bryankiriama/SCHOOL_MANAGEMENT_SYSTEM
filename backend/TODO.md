# Backend Refactoring TODO

## Phase 1: Core Files
- [ ] Fix backend/app/models/models.py - Keep only SQLAlchemy models
- [ ] Fix backend/app/database.py - Keep only database configuration
- [ ] Fix backend/app/utils/auth.py - Keep only auth utilities
- [ ] Fix backend/app/dependencies.py - Proper dependency functions
- [ ] Complete backend/app/schemas.py - All Pydantic schemas

## Phase 2: Routes
- [ ] Fix backend/app/routes/auth.py - Proper auth routes only
- [ ] Fix backend/app/routes/departments.py - Proper department routes only
- [ ] Fix backend/app/routes/courses.py - Proper course routes only
- [ ] Fix backend/app/routes/enrollments.py - Proper enrollment routes only

## Phase 3: Testing
- [ ] Verify imports work correctly
- [ ] Test API endpoints

