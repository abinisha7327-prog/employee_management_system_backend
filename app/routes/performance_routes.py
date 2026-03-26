from fastapi import APIRouter
from datetime import datetime
from app.schemas.performance_schema import PerformanceInput
from app.utils.performance_calc import calculate_performance
from app.config.database import performance_collection

router = APIRouter(prefix="/performance")

# POST
@router.post("/predict")
def predict_performance(data: PerformanceInput):

    score, result = calculate_performance(
        data.attendance,
        data.projectsCompleted,
        data.experience,
        data.leave
    )

    record = {
        
        "name": data.name,
        "attendance": data.attendance,
        "projectsCompleted": data.projectsCompleted,
        "experience": data.experience,
        "leave": data.leave,
        "score": score,
        "performance": result,
        "month": datetime.now().strftime("%B")
    }

    performance_collection.insert_one(record)

    return record


# ✅ VERY IMPORTANT
@router.get("")
def get_performance():
    data = []
    for item in performance_collection.find():
        item["_id"] = str(item["_id"])
        data.append(item)
    return data

@router.get("/by-id/{id}")
def get_performance_by_id(id: str):

    record = performance_collection.find_one(
        {"employee_id": id},
        sort=[("_id", -1)]
    )

    if record:
        record["_id"] = str(record["_id"])
        return record

    return {"message": "No Data"}