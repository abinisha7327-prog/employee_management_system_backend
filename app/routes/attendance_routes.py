from fastapi import APIRouter
import json
import os

router = APIRouter()

FILE_PATH = "attendance.json"

# ✅ Safe read
def read_data():
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, "r") as f:
            return json.load(f)
    except:
        return []   # file empty/corrupt இருந்தா crash ஆகாது

# ✅ Safe write
def write_data(data):
    with open(FILE_PATH, "w") as f:
        json.dump(data, f, indent=4)

# ✅ POST (Improved)
@router.post("/attendance")
def add_attendance(data: dict):

    print("Received:", data)  # 🔥 debug

    # ✅ Validation
    if not data.get("name") or not data.get("status") or not data.get("date"):
        return {"error": "All fields required"}

    records = read_data()

    # ✅ Prevent duplicate (same name + date)
    for record in records:
        if record["name"] == data["name"] and record["date"] == data["date"]:
            return {"message": "Attendance already marked for this date"}

    records.append(data)
    write_data(records)

    print("Saved:", data)

    return {"message": "Attendance added successfully"}
  
# ✅ GET
@router.get("/attendance")
def get_attendance():        
    return read_data()