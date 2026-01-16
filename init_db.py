import sqlite3

conn = sqlite3.connect("student.db")
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT UNIQUE NOT NULL,
    course TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Database and table created successfully")
