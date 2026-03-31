from db.database import engine
from db.student_model import Student_db

Student_db.metadata.create_all(bind=engine)

print("✅ Table created successfully!")