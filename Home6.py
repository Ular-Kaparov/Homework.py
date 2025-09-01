import sqlite3

conn = sqlite3.connect("school.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT,
    gpa REAL
)
""")

cursor.executemany("""
INSERT INTO students (name, age, grade, gpa) VALUES (?, ?, ?, ?)
""", [
    ("Азамат", 19, "1-course", 3.4),
    ("Айжан", 18, "2-course", 3.9),
    ("Бекзат", 20, "3-course", 2.8),
    ("Медина", 21, "4-course", 3.7),
    ("Канат", 17, "1-course", 3.1)
])

print("\nВсе студенты:")
cursor.execute("SELECT * FROM students")
print(cursor.fetchall())

print("\nСтуденты старше 18:")
cursor.execute("SELECT name, age FROM students WHERE age > 18")
print(cursor.fetchall())

cursor.execute("UPDATE students SET gpa = 3.8 WHERE name = 'Азамат'")
cursor.execute("DELETE FROM students WHERE name = 'Канат'")

cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    teacher TEXT
)
""")

cursor.executemany("""
INSERT INTO courses (title, teacher) VALUES (?, ?)
""", [
    ("Python", "Иванов"),
    ("Math", "Петров"),
    ("History", "Сидоров")
])

cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
)
""")

cursor.executemany("""
INSERT INTO enrollments (student_id, course_id) VALUES (?, ?)
""", [
    (1, 1),
    (2, 2),
    (3, 1),
    (4, 3),
    (2, 1)
])

print("\nСтуденты и их курсы:")
cursor.execute("""
SELECT students.name, courses.title
FROM enrollments
JOIN students ON enrollments.student_id = students.id
JOIN courses ON enrollments.course_id = courses.id
""")
print(cursor.fetchall())

conn.commit()
conn.close()