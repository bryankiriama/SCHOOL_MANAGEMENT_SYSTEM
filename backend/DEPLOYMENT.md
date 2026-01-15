# School Management System Backend Deployment Guide

## Deployment to Render

This guide provides step-by-step instructions for deploying the School Management System backend to Render.

## Prerequisites

- GitHub account
- Render account (free tier is sufficient)
- Your code pushed to a GitHub repository

## Deployment Methods

### Method 1: Render Blueprint (Recommended)

This method uses Render's Blueprint feature which automatically configures the web service.

#### Steps:

1. **Push your code to GitHub**
   ```bash
   git add .
   git commit -m "Prepare for Render deployment"
   git push origin main
   ```

2. **Create PostgreSQL Database First**
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Click "New +" and select "PostgreSQL"
   - Configure:
     - Name: `school-management-db`
     - Database: `school_management`
     - User: `school_management_user`
   - Click "Create Database"
   - Wait for the database to be ready (green status)
   - Copy the "Connection String" (you'll need this later)

3. **Create Render Blueprint**
   - Click "New +" and select "Blueprint"
   - Connect your GitHub repository
   - Render will automatically detect the `render.yaml` file
   - In "Environment Variables", add:
     - `DATABASE_URL`: Paste your PostgreSQL connection string
     - `SECRET_KEY`: Generate a secure random key (e.g., `openssl rand -hex 32`)
     - `ALGORITHM`: `HS256`
     - `ACCESS_TOKEN_EXPIRE_MINUTES`: `30`
   - Review the configuration and click "Apply"

4. **Verify Deployment**
   - Render will create the web service (`school-management-backend`)
   - Wait for the build to complete (green status)
   - Click the web service URL to test

### Method 2: Manual Deployment

#### Steps:

1. **Create PostgreSQL Database**
   - Go to [Render Dashboard](https://dashboard.render.com)
   - Click "New +" and select "PostgreSQL"
   - Configure:
     - Name: `school-management-db`
     - Database: `school_management`
     - User: `school_management_user`
   - Copy the "Connection String" (starts with `postgres://`)

2. **Create Web Service**
   - Click "New +" and select "Web Service"
   - Connect your GitHub repository
   - Configure:
     - Name: `school-management-backend`
     - Environment: `Python`
     - Build Command: `pip install -r requirements.txt`
     - Start Command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
   - In "Environment Variables", add:
     - `DATABASE_URL`: Paste your PostgreSQL connection string
     - `SECRET_KEY`: Generate a secure random key (e.g., `openssl rand -hex 32`)
     - `ALGORITHM`: `HS256`
     - `ACCESS_TOKEN_EXPIRE_MINUTES`: `30`

3. **Deploy**
   - Click "Create Web Service"
   - Wait for the build to complete
   - Test the deployment

## Environment Variables

The following environment variables are required for production:

| Variable | Description | Required |
|----------|-------------|----------|
| `DATABASE_URL` | PostgreSQL connection string | Yes |
| `SECRET_KEY` | JWT secret key for authentication | Yes |
| `ALGORITHM` | JWT algorithm (default: HS256) | No |
| `ACCESS_TOKEN_EXPIRE_MINUTES` | Token expiration time (default: 30) | No |

## Database Migrations

For existing databases, run migrations:

1. **Using Render Shell**
   - Go to your web service
   - Click "Shell" to open a terminal
   - Run: `alembic upgrade head`

2. **Auto-migration (Recommended)**
   - The `render.yaml` blueprint includes migration commands
   - Database tables are created automatically on first run

## Testing the Deployment

### Health Check

```bash
curl https://your-service-name.onrender.com/
```

Expected response:
```json
{"message": "School Management System API"}
```

### API Endpoints

- `GET /` - Health check
- `POST /auth/register` - Register new user
- `POST /auth/login` - User login
- `GET /auth/me` - Get current user
- `GET /departments` - List departments
- `POST /departments` - Create department (admin only)
- `GET /courses` - List courses
- `POST /courses` - Create course (admin only)
- `GET /enrollments` - List enrollments
- `POST /enrollments` - Create enrollment

## Troubleshooting

### Build Failures

1. **Missing dependencies**
   - Ensure `requirements.txt` is in the root directory
   - Check all package versions are compatible

2. **Database connection errors**
   - Verify `DATABASE_URL` is set correctly
   - Check the database is in the same region as the web service

3. **Import errors**
   - Ensure all Python packages are imported correctly
   - Check the directory structure matches the imports

### Runtime Errors

1. **Application won't start**
   - Check logs in Render dashboard
   - Verify all environment variables are set
   - Ensure the start command is correct

2. **Database tables not created**
   - Run migrations manually via Shell
   - Check database connection string

## Scaling and Performance

### Free Tier Limitations

- Web service sleeps after 15 minutes of inactivity
- Database limited to 1GB storage
- No automatic backups on free tier

### Production Recommendations

1. **Upgrade to paid plan** for:
   - Always-on web service
   - Automated backups
   - Better performance

2. **Add monitoring**
   - Set up health checks
   - Configure alerts for errors

3. **Security considerations**
   - Use strong `SECRET_KEY`
   - Restrict CORS origins in production
   - Enable HTTPS only

## Rollback Procedure

If deployment fails:

1. **From Render Dashboard**
   - Go to "Deployments" tab
   - Click "Rollback" on a previous successful deployment

2. **Via Git**
   ```bash
   git revert <commit-hash>
   git push origin main
   ```

## Additional Resources

- [Render Documentation](https://render.com/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Alembic Documentation](https://alembic.sqlalchemy.org)

## Support

For deployment issues:
1. Check Render service logs
2. Review application error logs
3. Verify environment variables
4. Test database connectivity

