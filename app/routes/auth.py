from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
import secrets
from app.config import STATIC_EMAIL, STATIC_PASSWORD, STATIC_USERNAME

router = APIRouter(prefix="/auth", tags=["Authentication"])


class LoginRequest(BaseModel):
    username: str
    password: str

class Login1Request(BaseModel):
    username: str

@router.post("/login")
def login(payload: LoginRequest):
    if payload.username != STATIC_USERNAME or payload.password != STATIC_PASSWORD:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    token = secrets.token_urlsafe(32)
    return {"success": True, "token": token}
    
@router.post("/login1")
def login1(payload: Login1Request):
    if payload.username != STATIC_USERNAME:
        raise HTTPException(status_code=401, detail="Invalid username")

    token = secrets.token_urlsafe(32)
    return {"success": True, "token": token}