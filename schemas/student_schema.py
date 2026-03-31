from pydantic import BaseModel

class Student(BaseModel):
    student_id: str
    first_name: str | None = None
    last_name: str | None = None
    age: int | None = None
    major: str | None = None
    gpa: float | None = None
    attendance: float | None = None
    scholarship: int | None = None
    city: str | None = None
    status: str | None = None

    class Config:
        from_attributes = True  