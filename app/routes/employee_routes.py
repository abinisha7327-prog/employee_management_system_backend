from fastapi import APIRouter
from app.config.database import employee_collection, prediction_collection
from app.models.employee_model import Employee
from bson import ObjectId

router = APIRouter()


# ==============================
# ✅ NEW: PERFORMANCE FUNCTION
# ==============================
def calculate_performance(projects, experience):
    return (projects * 2) + (experience * 1.5)


# ==============================
# ADD EMPLOYEE (EXISTING)
# ==============================
@router.post("/add_employee")
def add_employee(employee: Employee):

    employee_dict = employee.dict()

    employee_collection.insert_one(employee_dict)

    return {"message": "Employee added successfully"}


# ==============================
# GET EMPLOYEES (EXISTING)
# ==============================
@router.get("/employees")
def get_employees():

    employees = []

    for emp in employee_collection.find():
        emp["_id"] = str(emp["_id"])
        employees.append(emp)

    return employees


# ==============================
# DELETE EMPLOYEE (EXISTING)
# ==============================
@router.delete("/delete_employee/{id}")
def delete_employee(id: str):

    employee_collection.delete_one({"_id": ObjectId(id)})

    return {"message": "Employee deleted"}


# ==============================
# GET SINGLE EMPLOYEE (UPDATED LOGIC ADD ONLY)
# ==============================
@router.get("/employee/{id}")
def get_employee(id: str):

    employee = employee_collection.find_one({"_id": ObjectId(id)})

    if not employee:
        return {"message": "Employee not found"}

    prediction = prediction_collection.find_one({"employee_id": id})

    # ✅ NEW: calculate performance
    performance = calculate_performance(
        prediction.get("projectsCompleted", 0) if prediction else 0,
        prediction.get("experience", 0) if prediction else 0
    )

    result = {
        "_id": str(employee["_id"]),
        "name": employee.get("name"),
        "email": employee.get("email"),
        "department": employee.get("department"),
        "experience": prediction.get("experience") if prediction else 0,
        "projects": prediction.get("projectsCompleted") if prediction else 0,

        # ✅ NEW FIELD
        "performance": performance
    }

    return result


# ==============================
# ✅ NEW: LOGIN API
# ==============================
@router.post("/login")
def login(data: dict):

    user = employee_collection.find_one({"email": data.get("email")})

    if not user or user.get("password") != data.get("password"):
        return {"message": "Invalid email or password"}

    return {
        "message": "Login success",
        "employee_id": str(user["_id"])
    }