from fastapi import APIRouter
from app.config.database import users_collection   # 👈 un DB connection file

router = APIRouter()

@router.get("/hrs")
def get_hr_users():
    users = list(users_collection.find())   # 👈 DB la irundhu edukkum

    hr_users = []
    for user in users:
        if str(user.get("role", "")).lower() == "hr":
            user["_id"] = str(user["_id"])  # MongoDB fix
            hr_users.append(user)

    return hr_users