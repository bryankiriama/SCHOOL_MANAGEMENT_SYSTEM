from datetime import timedelta
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.database import get_db
<<<<<<< HEAD
from app.schemas import UserRegister, UserLogin, PasswordReset, UserResponse, TokenResponse
from app.models.models import User
from app.utils.auth import hash_password, verify_password, create_access_token
=======
from app.schemas import UserRegister, UserLogin, PasswordReset, TokenResponse
from app.models.models import User
from app.utils.auth import (
    hash_password,
    verify_password,
    create_access_token,
    create_refresh_token,
    decode_token,
    TokenExpiredError,
    InvalidTokenError,
    env_config
)
>>>>>>> main
from app.dependencies import get_current_user

router = APIRouter(prefix="/auth", tags=["Authentication"])

<<<<<<< HEAD
@router.post("/register", response_model=UserResponse)
=======
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")
oauth2_scheme_optional = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login", auto_error=False)


@router.post("/register", response_model=dict)
>>>>>>> main
def register(user: UserRegister, db: Session = Depends(get_db)):
    """
    Register a new user.
    
    Args:
        user: User registration data
        db: Database session
        
    Returns:
        Success message
        
    Raises:
        HTTPException: 400 if email already registered
    """
    existing = db.query(User).filter(User.email == user.email).first()
    
    if existing:
<<<<<<< HEAD
        raise HTTPException(status_code=400, detail="Email already registered")
=======
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
>>>>>>> main
    
    new_user = User(
        full_name=user.full_name,
        email=user.email,
        hashed_password=hash_password(user.password),
        role=user.role
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
<<<<<<< HEAD
    return new_user

@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.email == user.email).first()
   
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = create_access_token({
        "sub": db_user.email, 
        "role": db_user.role.value if hasattr(db_user.role, 'value') else db_user.role
    })
    
    return {"access_token": token, "token_type": "bearer", "role": db_user.role}
=======
    
    return {"message": "User registered successfully", "user_id": new_user.id}

>>>>>>> main

@router.post("/login", response_model=TokenResponse)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db)
):
    """
    Authenticate user and return access token.
    
    Args:
        form_data: OAuth2 password form data (username = email, password)
        db: Database session
        
    Returns:
        Access token, token type, and user role
        
    Raises:
        HTTPException: 401 if invalid credentials
    """
    db_user = db.query(User).filter(User.email == form_data.username).first()
    
    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    if not verify_password(form_data.password, db_user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Create tokens
    access_token_expires = timedelta(minutes=env_config.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.email, "role": db_user.role},
        expires_delta=access_token_expires
    )
    
    refresh_token = create_refresh_token(
        data={"sub": db_user.email}
    )
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=refresh_token,
        token_type="bearer",
        role=db_user.role,
        expires_in=env_config.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.post("/refresh", response_model=TokenResponse)
def refresh_access_token(
    refresh_token: str,
    db: Session = Depends(get_db)
):
    """
    Refresh access token using refresh token.
    
    Args:
        refresh_token: Valid refresh token
        db: Database session
        
    Returns:
        New access token and refresh token
        
    Raises:
        HTTPException: 401 if invalid/expired refresh token
    """
    try:
        payload = decode_token(refresh_token)
    except TokenExpiredError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Refresh token has expired",
            headers={"WWW-Authenticate": "Bearer"}
        )
    except InvalidTokenError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(e),
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    if not payload.email:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid token payload",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Verify user still exists
    user = db.query(User).filter(User.email == payload.email).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    # Create new tokens
    access_token_expires = timedelta(minutes=env_config.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email, "role": user.role},
        expires_delta=access_token_expires
    )
    
    new_refresh_token = create_refresh_token(
        data={"sub": user.email}
    )
    
    return TokenResponse(
        access_token=access_token,
        refresh_token=new_refresh_token,
        token_type="bearer",
        role=user.role,
        expires_in=env_config.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    )


@router.patch("/reset-password", response_model=dict)
def reset_password(data: PasswordReset, db: Session = Depends(get_db)):
    """
    Reset user password.
    
    Args:
        data: Password reset data (email and new password)
        db: Database session
        
    Returns:
        Success message
        
    Raises:
        HTTPException: 404 if user not found
    """
    user = db.query(User).filter(User.email == data.email).first()
    
    if not user:
<<<<<<< HEAD
        raise HTTPException(status_code=404, detail="User not found")
    
    user.hashed_password = hash_password(data.new_password)
=======
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    user.password_hash = hash_password(data.new_password)
>>>>>>> main
    db.commit()
    
    return {"message": "Password reset successfully"}

<<<<<<< HEAD
@router.get("/me", response_model=UserResponse)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    return current_user

=======

@router.get("/me", response_model=dict)
def get_current_user_info(current_user: User = Depends(get_current_user)):
    """
    Get current authenticated user information.
    
    Args:
        current_user: Current authenticated user
        
    Returns:
        User information
    """
    return {
        "id": current_user.id,
        "full_name": current_user.full_name,
        "email": current_user.email,
        "role": current_user.role,
        "created_at": current_user.created_at
    }
>>>>>>> main
