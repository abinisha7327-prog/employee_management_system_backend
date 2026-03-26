from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth_routes import router as auth_router
from app.routes.employee_routes import router as employee_router
from app.routes.performance_routes import router as performance_router
from app.routes.hr_routes import router as hr_router
from app.routes.attendance_routes import router as attendance_router


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "API running"}

# ROUTERS
app.include_router(auth_router, prefix="/api/auth")
app.include_router(employee_router)
app.include_router(performance_router)
app.include_router(hr_router, prefix="/api")
app.include_router(attendance_router, prefix="/api")