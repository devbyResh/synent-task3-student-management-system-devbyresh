
# Student Management System
# Synent Technologies - Python Development Internship

import json
import os

FILE_NAME = "students.json"


# Load student records from JSON file
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Warning: Could not read student data.")
            return []
    return []


# Save student records to JSON file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add a new student
def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty!")
        return

    if any(student["id"] == student_id for student in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()
    age_input = input("Enter Student Age: ").strip()
    course = input("Enter Student Course: ").strip()

    if not name or not age_input or not course:
        print("All fields are required!")
        return

    try:
        age = int(age_input)
        if age <= 0:
            print("Age must be greater than zero!")
            return
    except ValueError:
        print("Please enter a valid age!")
        return

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "course": course
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# View all students
def view_students(students):
    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No student records found!")
        return

    for student in students:
        print("--------------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])

    print("--------------------------------")


# Search for a student
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID to search: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Student ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Course:", student["course"])
            return

    print("Student not found!")


# Update student details
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID to update: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("Leave a field blank to keep its current value.")

            name = input("Enter New Name: ").strip()
            age_input = input("Enter New Age: ").strip()
            course = input("Enter New Course: ").strip()

            if name:
                student["name"] = name

            if age_input:
                try:
                    age = int(age_input)
                    if age <= 0:
                        print("Age must be greater than zero!")
                        return
                    student["age"] = age
                except ValueError:
                    print("Invalid age! Update cancelled.")
                    return

            if course:
                student["course"] = course

            save_students(students)
            print("Student details updated successfully!")
            return

    print("Student not found!")


# Delete a student
def delete_student(students):
    print("\n===== DELETE STUDENT =====")

    student_id = input("Enter Student ID to delete: ").strip()

    for student in students:
        if student["id"] == student_id:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully!")
            return

    print("Student not found!")


# Main menu
def main():
    students = load_students()

    while True:
        print("\n========== STUDENT MANAGEMENT SYSTEM ==========")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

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
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please select 1 to 6.")


if __name__ == "__main__":
    main()
