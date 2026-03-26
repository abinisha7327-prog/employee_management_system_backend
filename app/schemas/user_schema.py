from pydantic import BaseModel, EmailStr
from typing import Optional

# 🔹 Register Schema
class RegisterUser(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Optional[str] = "HR"

# 🔹 Login Schema
class LoginUser(BaseModel):
    email: EmailStr
    password: str


# 🔹 User Serializer
def user_serializer(user) -> dict:
    return {
        "id": str(user["_id"]),
        "name": user["name"],
        "email": user["email"],
        "role": user["role"]
    }
