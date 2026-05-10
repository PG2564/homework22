import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Subquery example
cursor.execute("""
SELECT name, marks
FROM students
WHERE marks > (
    SELECT AVG(marks)
    FROM students
)
""")

results = cursor.fetchall()

for row in results:
    print(row)

conn.close()