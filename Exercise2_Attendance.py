
import sqlite3

conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Create attendance table
cursor.execute("""
CREATE TABLE IF NOT EXISTS attendance (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_name TEXT NOT NULL,
    attendance_date TEXT NOT NULL,
    status TEXT NOT NULL,
    UNIQUE(student_name, attendance_date)
)
""")

conn.commit()


# Function to record attendance
def record_attendance():
    student_name = input("Enter student name or ID: ")
    attendance_date = input("Enter date (YYYY-MM-DD): ")
    status = input("Enter status (Present/Absent): ").capitalize()

    if status not in ["Present", "Absent"]:
        print("Invalid attendance status.")
        return

    try:
        cursor.execute("""
        INSERT INTO attendance (student_name, attendance_date, status)
        VALUES (?, ?, ?)
        """, (student_name, attendance_date, status))

        conn.commit()
        print("Attendance successfully recorded.")

    except sqlite3.IntegrityError:
        print("Attendance already recorded for this date.")


# Function to search by student
def search_student():
    student_name = input("Enter student name or ID: ")

    cursor.execute("""
    SELECT * FROM attendance
    WHERE student_name = ?
    """, (student_name,))

    print("\nSTUDENT ATTENDANCE:")
    for row in cursor.fetchall():
        print(row)


# Function to search by date
def search_date():
    attendance_date = input("Enter date (YYYY-MM-DD): ")

    cursor.execute("""
    SELECT * FROM attendance
    WHERE DATE(attendance_date) = DATE(?)
    """, (attendance_date,))

    print("\nATTENDANCE RECORDS:")
    for row in cursor.fetchall():
        print(row)


# Function to display all attendance records
def show_all():
    cursor.execute("SELECT * FROM attendance")

    print("\nALL ATTENDANCE RECORDS:")
    for row in cursor.fetchall():
        print(row)


# Main menu
while True:
    print("\n===== ATTENDANCE RECORDING SYSTEM =====")
    print("1. Record Attendance")
    print("2. Search by Student")
    print("3. Search by Date")
    print("4. Show All Records")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        record_attendance()

    elif choice == "2":
        search_student()

    elif choice == "3":
        search_date()

    elif choice == "4":
        show_all()

    elif choice == "5":
        print("Attendance system closed.")
        break

    else:
        print("Invalid choice. Try again.")

conn.close()
