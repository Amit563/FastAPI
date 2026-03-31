import pandas as pd
from db.database import SessionLocal
from db.student_model import Student_db

# Load CSV
df = pd.read_csv("students_complete.csv")

# Clean column names
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

# ✅ FINAL FIX (important)
df = df.astype(object)
df = df.where(pd.notnull(df), None)

db = SessionLocal()

try:
    records = df.to_dict(orient="records")

    db.bulk_insert_mappings(Student_db, records)
    db.commit()

    print("✅ CSV data inserted into MySQL!")

except Exception as e:
    db.rollback()
    print("❌ Error:", e)

finally:
    db.close()