from fastapi import APIRouter, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr
from src.models.schemas import User
from src.auth import create_access_token, get_current_user
from datetime import timedelta

router = APIRouter()

# Dummy in-memory user store for demo
USERS = {
    "alice@acme.com": {"userId": "u123", "name": "Alice Rep", "role": "Sales Representative", "email": "alice@acme.com", "password": "password"},
    "bob@acme.com": {"userId": "u124", "name": "Bob Manager", "role": "Manager", "email": "bob@acme.com", "password": "password"},
    "admin@acme.com": {"userId": "u999", "name": "Admin User", "role": "Admin", "email": "admin@acme.com", "password": "adminpass"}
}

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    access_token: str
    token_type: str
    user: User

@router.post("/token", response_model=TokenResponse)
def login(req: LoginRequest):
    user = USERS.get(req.email)
    if not user or user["password"] != req.password:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    token = create_access_token({"sub": user["userId"], "role": user["role"]}, timedelta(minutes=60))
    return TokenResponse(access_token=token, token_type="bearer", user=User(**user))

@router.get("/me", response_model=User)
def get_me(current=Depends(get_current_user)):
    for u in USERS.values():
        if u["userId"] == current.userId:
            return User(**u)
    raise HTTPException(status_code=404, detail="User not found")
