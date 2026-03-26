from pydantic import BaseModel

class PerformanceInput(BaseModel):
    name: str
    attendance: int
    projectsCompleted: int
    experience: int
    leave: int
    