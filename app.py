from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session

from db.database import SessionLocal
from db.student_model import Student_db
from actions.queries import get_all_students, get_student_by_id, filter_students
from schemas.student_schema import Student

app = FastAPI(
    title="Student API",
    description="API to manage student data from MySQL database",
    version="1.0.0"
)


## Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


##  Get All
@app.get(
    "/students",
    response_model=list[Student],
    summary="Get all students",
    description="Fetch all student records from the database."
)
def get_students(db: Session = Depends(get_db)):
    data = get_all_students(db)
    return [Student.model_validate(obj) for obj in data]


##  Get by ID
@app.get(
    "/students/{student_id}",
    response_model=Student,
    summary="Get student by ID",
    description="Fetch a single student using student_id."
)
def get_student(student_id: str, db: Session = Depends(get_db)):
    student = get_student_by_id(db, student_id)

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    return Student.model_validate(student)


## Create Student

@app.post(
    "/students",
    response_model=Student,
    summary="Create new student",
    description="Add a new student record to the database."
)
def create_student(student: Student, db: Session = Depends(get_db)):
    # Check if already exists
    existing = db.query(Student_db).filter(Student_db.student_id == student.student_id).first()

    if existing:
        raise HTTPException(status_code=400, detail="Student already exists")

    new_student = Student_db(**student.model_dump())

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return Student.model_validate(new_student)


## Update student by ID

@app.put(
    "/students/{student_id}",
    response_model=Student,
    summary="Update student",
    description="Update an existing student record."
)
def update_student(student_id: str, updated_data: Student, db: Session = Depends(get_db)):
    student = db.query(Student_db).filter(Student_db.student_id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # Update fields
    for key, value in updated_data.model_dump().items():
        setattr(student, key, value)

    db.commit()
    db.refresh(student)

    return Student.model_validate(student)


##  Delete
@app.delete(
    "/students/{student_id}",
    summary="Delete student",
    description="Delete a student record from the database."
)
def delete_student(student_id: str, db: Session = Depends(get_db)):
    student = db.query(Student_db).filter(Student_db.student_id == student_id).first()

    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    db.delete(student)
    db.commit()

    return {"message": "Student deleted successfully"}


##  Filter

@app.get(
    "/filter/",
    response_model=list[Student],
    summary="Filter students",
    description="Filter students by column name and value."
)
def filter_data(column: str, value: str, db: Session = Depends(get_db)):
    try:
        result = filter_students(db, column, value)

        if not result:
            return []

        return [Student.model_validate(obj) for obj in result]

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


## Pagination

@app.get(
    "/students_paginated/",
    response_model=dict,
    summary="Get paginated students",
    description="Fetch students with pagination using page and limit."
)
def get_paginated(
    page: int = Query(1, ge=1, description="Page number"),
    limit: int = Query(10, ge=1, description="Number of records per page"),
    db: Session = Depends(get_db)
):
    query = db.query(Student_db)

    total = query.count()
    data = query.offset((page - 1) * limit).limit(limit).all()

    return {
        "page": page,
        "limit": limit,
        "total": total,
        "data": [Student.model_validate(obj) for obj in data]
    }