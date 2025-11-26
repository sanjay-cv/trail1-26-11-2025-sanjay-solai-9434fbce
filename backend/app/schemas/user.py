from pydantic import BaseModel, EmailStr

class User(BaseModel):
    userId: str
    name: str
    email: EmailStr
    role: str

class UserCreateRequest(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: str

class UserLoginRequest(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str
