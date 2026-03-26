from pydantic import BaseModel, EmailStr
from typing import Optional

class RegisterModel(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "hr"


class LoginModel(BaseModel):
    email: EmailStr
    password: str
