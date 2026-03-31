from sqlalchemy import Column, String, Integer,Float
from db.database import Base

class Student_db(Base):
    __tablename__  =  "students"

    student_id = Column(String(225), primary_key=True, index=True)
    first_name = Column(String(225))
    last_name = Column(String(225))
    age = Column(Integer)
    major = Column(String(225))
    gpa = Column(Float)
    attendance = Column(Float)
    scholarship = Column(Integer)
    city = Column(String(225))
    status = Column(String(225))