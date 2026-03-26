from pydantic import BaseModel, EmailStr

class HR(BaseModel):
    name: str
    email: EmailStr
    password: str
