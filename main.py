import json
import os

FILE_NAME = "students.json"

# Load students from file
def load_students():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save students to file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)

# Add Student
def add_student(students):
    name = input("Enter Student Name: ")
    roll = input("Enter Roll Number: ")
    course = input("Enter Course: ")

    student = {
        "name": name,
        "roll": roll,
        "course": course
    }

    students.append(student)
    save_students(students)

    print("\n✅ Student Added Successfully!")

# View Students
def view_students(students):
    if len(students) == 0:
        print("\nNo students found.")
        return

    print("\n===== Student Records =====")

    for student in students:
        print(f"Name   : {student['name']}")
        print(f"Roll   : {student['roll']}")
        print(f"Course : {student['course']}")
        print("-" * 30)

# Search Student
def search_student(students):
    roll = input("Enter Roll Number: ")

    for student in students:
        if student["roll"] == roll:
            print("\nStudent Found")
            print(student)
            return

    print("\n❌ Student Not Found")

# Update Student
def update_student(students):
    roll = input("Enter Roll Number to Update: ")

    for student in students:
        if student["roll"] == roll:
            student["name"] = input("New Name: ")
            student["course"] = input("New Course: ")

            save_students(students)

            print("\n✅ Student Updated Successfully")
            return

    print("\n❌ Student Not Found")

# Delete Student
def delete_student(students):
    roll = input("Enter Roll Number to Delete: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)

            save_students(students)

            print("\n✅ Student Deleted Successfully")
            return

    print("\n❌ Student Not Found")


# Main Program
students = load_students()

while True:
    print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_student(students)

    elif choice == "2":
        view_students(students)

    elif choice == "3":
        search_student(students)

    elif choice == "4":
        update_student(students)

    elif choice == "5":
        delete_student(students)

    elif choice == "6":
        print("\nThank You!")
        break

    else:
        print("\nInvalid Choice. Try Again.")