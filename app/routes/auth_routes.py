from fastapi import APIRouter, HTTPException
from app.config.database import users_collection
from app.utils.hashing import hash_password, verify_password
from app.models.user_model import RegisterModel, LoginModel
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta

from app.utils.token import create_access_token

router = APIRouter()

# ==========================
# REGISTER
# ==========================
@router.post("/register")
async def register(user: dict):

    # check if email already exists
    existing_user = users_collection.find_one({"email": user["email"]})

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # hash password
    user["password"] = hash_password(user["password"])

    user["performanceScore"] = 0
    user["completedTasks"] = 0
    # insert user
    result = users_collection.insert_one(user)

    return {
        "message": "User registered successfully",
        "user_id": str(result.inserted_id)
        
    }


# ==========================
# LOGIN
# ==========================
@router.post("/login")
async def login(data: dict):

    user = users_collection.find_one({"email": data["email"]})

    if not user:
        raise HTTPException(status_code=401, detail="Invalid email")

    if not verify_password(data["password"], user["password"]):
        raise HTTPException(status_code=401, detail="Invalid password")

    # create JWT token
    access_token = create_access_token(
        data={
            "email": str(user["email"]),
            "role": user["role"]
        }
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "role": user["role"],
        
    }