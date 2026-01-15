"""
Authentication utilities for JWT token management.
Handles password hashing, token creation/decoding, and user authentication.
"""

import logging
from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel, EmailStr

from app.utils.logger import setup_logger

# Initialize logger
logger = setup_logger(__name__)

# Password hashing configuration
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

<<<<<<< HEAD
def hash_password(password: str):
    return pwd_context.hash(password)
    
def verify_password(plain_password: str, hashed_password: str):
    return pwd_context.verify(plain_password, hashed_password)
=======

class TokenData(BaseModel):
    """Pydantic model for typed token payload."""
    email: Optional[EmailStr] = None
    role: Optional[str] = None
    exp: Optional[datetime] = None
>>>>>>> main


class TokenPayload(BaseModel):
    """Complete token payload structure."""
    sub: EmailStr  # Subject (user email)
    role: str      # User role for authorization
    exp: datetime  # Expiration time


class AuthenticationError(Exception):
    """Base authentication error."""
    pass


class TokenExpiredError(AuthenticationError):
    """Raised when token has expired."""
    pass


class InvalidTokenError(AuthenticationError):
    """Raised when token is invalid."""
    pass


class EnvironmentVariableError(AuthenticationError):
    """Raised when required environment variables are missing."""
    pass


# Environment variable configuration
class EnvConfig:
    """Environment configuration with validation."""
    
    _instance: Optional["EnvConfig"] = None
    _validated: bool = False
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def __init__(self):
        if not self._validated:
            self.SECRET_KEY: str = ""
            self.ALGORITHM: str = "HS256"
            self.ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
            self.REFRESH_TOKEN_EXPIRE_DAYS: int = 7
            self._load_env_vars()
            EnvConfig._validated = True
    
    def _load_env_vars(self):
        """Load and validate environment variables."""
        from dotenv import load_dotenv
        import os
        
        load_dotenv()
        
        # Required variables
        secret_key = os.getenv("SECRET_KEY")
        if not secret_key:
            error_msg = "SECRET_KEY environment variable is not set"
            logger.error(error_msg)
            raise EnvironmentVariableError(error_msg)
        self.SECRET_KEY = secret_key
        
        # Optional variables with defaults
        self.ALGORITHM = os.getenv("ALGORITHM", "HS256")
        
        expire_minutes = os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES")
        if expire_minutes:
            try:
                self.ACCESS_TOKEN_EXPIRE_MINUTES = int(expire_minutes)
            except ValueError:
                logger.warning(
                    f"Invalid ACCESS_TOKEN_EXPIRE_MINUTES: {expire_minutes}. "
                    f"Using default: 30"
                )
        
        expire_days = os.getenv("REFRESH_TOKEN_EXPIRE_DAYS")
        if expire_days:
            try:
                self.REFRESH_TOKEN_EXPIRE_DAYS = int(expire_days)
            except ValueError:
                logger.warning(
                    f"Invalid REFRESH_TOKEN_EXPIRE_DAYS: {expire_days}. "
                    f"Using default: 7"
                )
        
        logger.info("Environment variables loaded and validated successfully")


# Global config instance
env_config = EnvConfig()


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt.
    
    Args:
        password: Plain text password
        
    Returns:
        Hashed password string
    """
    hashed = pwd_context.hash(password)
    logger.debug("Password hashed successfully")
    return hashed


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash.
    
    Args:
        plain_password: Plain text password to verify
        hashed_password: Stored password hash
        
    Returns:
        True if password matches, False otherwise
    """
    is_valid = pwd_context.verify(plain_password, hashed_password)
    if is_valid:
        logger.debug("Password verification successful")
    else:
        logger.warning("Password verification failed")
    return is_valid


def create_access_token(
    data: dict,
    expires_delta: Optional[timedelta] = None
) -> str:
    """
    Create a JWT access token.
    
    Args:
        data: Payload data to encode (must include 'sub' and 'role')
        expires_delta: Optional custom expiration time
        
    Returns:
        Encoded JWT token string
    """
    to_encode = data.copy()
    
    # Calculate expiration time
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=env_config.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    
    # Add expiration to payload
    to_encode.update({"exp": expire})
    
    # Add issued at time for audit
    to_encode.update({"iat": datetime.now(timezone.utc)})
    
    # Create token
    encoded_jwt = jwt.encode(
        to_encode,
        env_config.SECRET_KEY,
        algorithm=env_config.ALGORITHM
    )
    
    logger.debug(f"Access token created for subject: {data.get('sub')}")
    return encoded_jwt


def create_refresh_token(
    data: dict,
    expires_delta: Optional[timedelta] = None
) -> str:
    """
    Create a JWT refresh token with longer expiration.
    
    Args:
        data: Payload data to encode (must include 'sub')
        expires_delta: Optional custom expiration time
        
    Returns:
        Encoded JWT refresh token string
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            days=env_config.REFRESH_TOKEN_EXPIRE_DAYS
        )
    
    to_encode.update({"exp": expire, "type": "refresh"})
    to_encode.update({"iat": datetime.now(timezone.utc)})
    
    encoded_jwt = jwt.encode(
        to_encode,
        env_config.SECRET_KEY,
        algorithm=env_config.ALGORITHM
    )
    
    logger.debug(f"Refresh token created for subject: {data.get('sub')}")
    return encoded_jwt


def decode_token(token: str) -> TokenData:
    """
    Decode and validate a JWT token.
    
    Args:
        token: JWT token string to decode
        
    Returns:
        TokenData object with decoded payload
        
    Raises:
        TokenExpiredError: If token has expired
        InvalidTokenError: If token is invalid
    """
    try:
        payload = jwt.decode(
            token,
            env_config.SECRET_KEY,
            algorithms=[env_config.ALGORITHM]
        )
        
        # Extract and validate required claims
        email: Optional[str] = payload.get("sub")
        role: Optional[str] = payload.get("role")
        exp: Optional[datetime] = payload.get("exp")
        
        if email is None:
            logger.warning("Token missing 'sub' claim")
            raise InvalidTokenError("Token missing subject claim")
        
        token_data = TokenData(
            email=email,
            role=role,
            exp=datetime.fromtimestamp(exp, tz=timezone.utc) if exp else None
        )
        
        logger.debug(f"Token decoded successfully for: {email}")
        return token_data
        
    except jwt.ExpiredSignatureError:
        logger.warning("Token has expired")
        raise TokenExpiredError("Token has expired")
    except JWTError as e:
        logger.warning(f"Invalid token: {str(e)}")
        raise InvalidTokenError(f"Invalid token: {str(e)}")


def decode_token_unsafe(token: str) -> Optional[dict]:
    """
    Decode token without raising exceptions (for logging/debugging).
    
    Args:
        token: JWT token string
        
    Returns:
        Decoded payload dict or None if decoding fails
    """
    try:
        payload = jwt.decode(
            token,
            env_config.SECRET_KEY,
            algorithms=[env_config.ALGORITHM]
        )
        return payload
    except JWTError:
        return None

<<<<<<< HEAD
=======

def validate_token_structure(payload: dict) -> tuple[bool, str]:
    """
    Validate that token payload has required structure.
    
    Args:
        payload: Decoded token payload
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_claims = ["sub", "role"]
    
    for claim in required_claims:
        if claim not in payload:
            return False, f"Token missing required claim: {claim}"
    
    # Validate sub is a string (email)
    if not isinstance(payload["sub"], str):
        return False, "Token 'sub' claim must be a string"
    
    # Validate role is a string
    if not isinstance(payload["role"], str):
        return False, "Token 'role' claim must be a string"
    
    return True, ""


def get_token_expiry_time(token: str) -> Optional[datetime]:
    """
    Extract expiration time from a token without full validation.
    
    Args:
        token: JWT token string
        
    Returns:
        Expiration datetime or None if unable to extract
    """
    try:
        payload = jwt.decode(
            token,
            env_config.SECRET_KEY,
            algorithms=[env_config.ALGORITHM],
            options={"verify_exp": False}
        )
        exp = payload.get("exp")
        if exp:
            return datetime.fromtimestamp(exp, tz=timezone.utc)
        return None
    except JWTError:
        return None

>>>>>>> main
