# TODO: Alembic Setup and Tests

## Step 1: Configure Alembic env.py
- [x] Import Base from app.database
- [x] Set target_metadata = Base.metadata
- [x] Configure SQLAlchemy URL from environment

## Step 2: Configure alembic.ini
- [x] Set sqlalchemy.url from environment or default (handled in env.py)

## Step 3: Generate initial migration
- [ ] Run `alembic revision --autogenerate`
- [ ] Verify migration file created

## Step 4: Create test file
- [ ] Create backend/tests/test_models.py
- [ ] Add tests for model creation
- [ ] Add tests for relationships
- [ ] Add tests for enum values

## Step 5: Run migrations
- [ ] Run `alembic upgrade head`

## Step 6: Run tests
- [ ] Install pytest if needed
- [ ] Run tests with pytest

