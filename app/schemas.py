from pydantic import BaseModel, Field

class StudentBase(BaseModel):
    name: str = Field(..., min_length=1)
    faculty: str = Field(..., min_length=1)
    course: str = Field(..., min_length=1)
    grade: float = Field(..., ge=0, le=100)

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int
    
    class Config:
        from_attributes = True
