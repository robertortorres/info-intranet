import os
from datetime import datetime, timedelta
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Request, HTTPException, status
from fastapi.responses import RedirectResponse

SECRET_KEY = os.getenv("SECRET_KEY", "medsel-super-secret-key-2024")
ALGORITHM  = "HS256"
TOKEN_EXPIRE_HOURS = 8

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)


def create_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(hours=TOKEN_EXPIRE_HOURS))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def decode_token(token: str) -> Optional[dict]:
    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError:
        return None


def get_token_from_request(request: Request) -> Optional[str]:
    # Cookie first, then Authorization header
    token = request.cookies.get("medsel_token")
    if not token:
        auth = request.headers.get("Authorization", "")
        if auth.startswith("Bearer "):
            token = auth[7:]
    return token


def get_current_user_payload(request: Request) -> Optional[dict]:
    token = get_token_from_request(request)
    if not token:
        return None
    return decode_token(token)


def require_viewer(request: Request):
    payload = get_current_user_payload(request)
    if not payload:
        raise HTTPException(status_code=302, headers={"Location": "/admin/login"})
    return payload


def require_admin_or_editor(request: Request):
    payload = get_current_user_payload(request)
    if not payload or payload.get("role") not in ("admin", "editor"):
        raise HTTPException(status_code=302, headers={"Location": "/admin/login"})
    return payload


def require_admin(request: Request):
    payload = get_current_user_payload(request)
    if not payload or payload.get("role") != "admin":
        raise HTTPException(status_code=302, headers={"Location": "/admin/login"})
    return payload
