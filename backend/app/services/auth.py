from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from passlib.context import CryptContext
from app.schemas.user import User, UserCreateRequest
from typing import Optional
import os

SECRET_KEY = os.getenv("SECRET_KEY", "changeme")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))

fake_users_db = {}
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/users/login")

roles = ["sales_rep", "manager", "admin"]

# In-memory user store for demo

def create_user(req: UserCreateRequest) -> User:
    if req.email in fake_users_db:
        raise HTTPException(status_code=400, detail="Email already registered")
    user = User(userId=f"u{len(fake_users_db)+1}", name=req.name, email=req.email, role=req.role)
    fake_users_db[req.email] = {
        "user": user,
        "hashed_password": pwd_context.hash(req.password)
    }
    return user

def authenticate_user(email: str, password: str) -> Optional[User]:
    user_entry = fake_users_db.get(email)
    if not user_entry:
        return None
    if not pwd_context.verify(password, user_entry["hashed_password"]):
        return None
    return user_entry["user"]

def create_access_token(user: User) -> str:
    import datetime
    from jose import jwt
    data = {"sub": user.email, "role": user.role, "userId": user.userId}
    expire = datetime.datetime.utcnow() + datetime.timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    data.update({"exp": expire})
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)) -> User:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
        user_entry = fake_users_db.get(email)
        if not user_entry:
            raise credentials_exception
        return user_entry["user"]
    except JWTError:
        raise credentials_exception

def get_current_active_user(user: User = Depends(get_current_user)) -> User:
    return user

def require_manager(user: User = Depends(get_current_user)) -> User:
    if user.role not in ["manager", "admin"]:
        raise HTTPException(status_code=403, detail="Manager or admin required")
    return user

def require_admin(user: User = Depends(get_current_user)) -> User:
    if user.role != "admin":
        raise HTTPException(status_code=403, detail="Admin required")
    return user
