import json
import os

# Student Class
class Student:
    def __init__(self, student_id, name, grade):
        self.id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "grade": self.grade
        }


# Manager Class
class StudentManager:
    def __init__(self, filename="students.json"):
        self.filename = filename
        self.students = self.load_students()

    def load_students(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                return json.load(file)
        return []

    def save_students(self):
        with open(self.filename, "w") as file:
            json.dump(self.students, file, indent=4)

    def add_student(self):
        student_id = input("Enter ID: ")

        # Check unique ID
        for student in self.students:
            if student["id"] == student_id:
                print("❌ ID already exists!")
                return

        name = input("Enter Name: ")
        grade = input("Enter Grade: ")

        student = Student(student_id, name, grade)
        self.students.append(student.to_dict())
        self.save_students()
        print("✅ Student added successfully!")

    def view_students(self):
        if not self.students:
            print("No records found.")
            return

        print("\n--- Student List ---")
        for student in self.students:
            print(f"ID: {student['id']} | Name: {student['name']} | Grade: {student['grade']}")

    def update_student(self):
        student_id = input("Enter ID to update: ")

        for student in self.students:
            if student["id"] == student_id:
                student["name"] = input("Enter new name: ")
                student["grade"] = input("Enter new grade: ")
                self.save_students()
                print("✅ Updated successfully!")
                return

        print("❌ Student not found!")

    def delete_student(self):
        student_id = input("Enter ID to delete: ")

        for student in self.students:
            if student["id"] == student_id:
                self.students.remove(student)
                self.save_students()
                print("✅ Deleted successfully!")
                return

        print("❌ Student not found!")


# Menu
def main():
    manager = StudentManager()

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.view_students()
        elif choice == "3":
            manager.update_student()
        elif choice == "4":
            manager.delete_student()
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()