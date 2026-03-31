from sqlalchemy.orm import Session
from db.student_model import Student_db

def get_all_students(db: Session):
    return db.query(Student_db).all() ## SELECT * FROM student;


def get_student_by_id(db: Session, student_id: str):
    return db.query(Student_db).filter(Student_db.student_id == student_id).first()  ## SELECT * FROM student WHERE student_id = 'STU_10001';


def filter_students(db: Session, column: str, value: str):
    col = getattr(Student_db, column, None)
    if not col:
        raise Exception("Invalid column")
    return db.query(Student_db).filter(col == value).all() ## SELECT * FROM student WHERE city = 'Delhi';