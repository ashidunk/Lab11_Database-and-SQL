
import sqlite3

conn = sqlite3.connect("enrollment.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL
)
""")

# Create courses table
cursor.execute("""
CREATE TABLE IF NOT EXISTS courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL
)
""")

# Create enrollments junction table
cursor.execute("""
CREATE TABLE IF NOT EXISTS enrollments (
    enrollment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER,
    course_id INTEGER,
    UNIQUE(student_id, course_id),
    FOREIGN KEY(student_id) REFERENCES students(student_id),
    FOREIGN KEY(course_id) REFERENCES courses(course_id)
)
""")

# Insert 10 students
student_data = [
    ("Anna Reyes",),
    ("Carlos Dela Cruz",),
    ("Mika Santos",),
    ("Juan Dela Cruz",),
    ("Maria Garcia",),
    ("Pedro Cruz",),
    ("Sofia Ramos",),
    ("Daniel Lopez",),
    ("Angela Flores",),
    ("Mark Rivera",)
]

cursor.executemany(
    "INSERT OR IGNORE INTO students (full_name) VALUES (?)",
    student_data
)

# Insert 5 courses
course_data = [
    (1, "Programming"),
    (2, "Database Systems"),
    (3, "Mathematics"),
    (4, "Electronics"),
    (5, "Computer Networks")
]

cursor.executemany(
    "INSERT OR IGNORE INTO courses (course_id, course_name) VALUES (?, ?)",
    course_data
)

# Insert at least 15 enrollments
enrollment_data = [
    (1, 1), (1, 2),
    (2, 1), (2, 3),
    (3, 2), (3, 4),
    (4, 1), (4, 5),
    (5, 2), (5, 3),
    (6, 3), (6, 4),
    (7, 1), (7, 5),
    (8, 2), (9, 4),
    (10, 5)
]

cursor.executemany(
    "INSERT OR IGNORE INTO enrollments (student_id, course_id) VALUES (?, ?)",
    enrollment_data
)

conn.commit()


# Function to display all students
def show_students():
    cursor.execute("SELECT * FROM students")
    print("\nSTUDENTS:")
    for row in cursor.fetchall():
        print(row)


# Function to display all courses
def show_courses():
    cursor.execute("SELECT * FROM courses")
    print("\nCOURSES:")
    for row in cursor.fetchall():
        print(row)


# Function to enroll a student
def enroll_student():
    student_id = int(input("Enter student ID: "))
    course_id = int(input("Enter course ID: "))

    try:
        cursor.execute("""
        INSERT INTO enrollments (student_id, course_id)
        VALUES (?, ?)
        """, (student_id, course_id))

        conn.commit()
        print("Student successfully enrolled.")

    except sqlite3.IntegrityError:
        print("Warning: Duplicate enrollment or invalid ID.")


# Function to list courses of a student
def list_student_courses():
    student_id = int(input("Enter student ID: "))

    cursor.execute("""
    SELECT courses.course_name
    FROM enrollments
    JOIN courses ON enrollments.course_id = courses.course_id
    WHERE enrollments.student_id = ?
    """, (student_id,))

    print("\nEnrolled Courses:")
    for row in cursor.fetchall():
        print(row[0])


# Function to list students in a course
def list_course_students():
    course_id = int(input("Enter course ID: "))

    cursor.execute("""
    SELECT students.full_name
    FROM enrollments
    JOIN students ON enrollments.student_id = students.student_id
    WHERE enrollments.course_id = ?
    """, (course_id,))

    print("\nEnrolled Students:")
    for row in cursor.fetchall():
        print(row[0])


# Main menu
while True:
    print("\n===== COURSE ENROLLMENT TRACKER =====")
    print("1. Show Students")
    print("2. Show Courses")
    print("3. Enroll Student")
    print("4. List Courses of a Student")
    print("5. List Students in a Course")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_students()

    elif choice == "2":
        show_courses()

    elif choice == "3":
        enroll_student()

    elif choice == "4":
        list_student_courses()

    elif choice == "5":
        list_course_students()

    elif choice == "6":
        print("Program closed.")
        break

    else:
        print("Invalid choice. Try again.")

conn.close()
