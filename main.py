
import sqlite3

# Connect to database
conn = sqlite3.connect("school.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    grade TEXT
)
""")

conn.commit()


# CREATE
def add_student():
    name = input("Enter student name: ")
    age = int(input("Enter age: "))
    grade = input("Enter grade: ")

    cursor.execute(
        "INSERT INTO students (name, age, grade) VALUES (?, ?, ?)",
        (name, age, grade)
    )

    conn.commit()
    print("Student added successfully!")


# READ
def view_students():
    cursor.execute("SELECT * FROM students")
    records = cursor.fetchall()

    if records:
        print("\n--- Student Records ---")
        for row in records:
            print(row)
    else:
        print("No student records found!")


# UPDATE
def update_student():
    sid = int(input("Enter student ID: "))

    cursor.execute("SELECT * FROM students WHERE id=?", (sid,))
    record = cursor.fetchone()

    if record:
        name = input("Enter new name: ")
        age = int(input("Enter new age: "))
        grade = input("Enter new grade: ")

        cursor.execute(
            "UPDATE students SET name=?, age=?, grade=? WHERE id=?",
            (name, age, grade, sid)
        )

        conn.commit()
        print("Student updated successfully!")
    else:
        print("Student not found!")


# DELETE
def delete_student():
    sid = int(input("Enter student ID: "))

    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()

    if cursor.rowcount > 0:
        print("Student deleted successfully!")
    else:
        print("Student not found!")


# Main menu
while True:

    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Update Student")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        update_student()

    elif choice == "4":
        delete_student()

    elif choice == "5":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")

# Close database connection
conn.close()
