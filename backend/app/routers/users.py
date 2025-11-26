from fastapi import APIRouter, Depends, HTTPException, Body
from app.schemas.user import User, UserCreateRequest, UserLoginRequest, Token
from app.services.auth import create_user, authenticate_user, create_access_token, get_current_active_user

router = APIRouter()

@router.post("/register", response_model=User)
def register_user(req: UserCreateRequest = Body(...)):
    return create_user(req)

@router.post("/login", response_model=Token)
def login_user(req: UserLoginRequest = Body(...)):
    user = authenticate_user(req.email, req.password)
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    token = create_access_token(user)
    return Token(access_token=token, token_type="bearer")

@router.get("/me", response_model=User)
def get_me(user=Depends(get_current_active_user)):
    return user
