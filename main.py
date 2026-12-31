from database import create_table
from student_manager import add_student, view_students, delete_student, search_student

def main():
    create_table()
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Delete Student")
        print("4. Search Student")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Name: ")
            age = int(input("Age: "))
            course = input("Course: ")
            marks = float(input("Marks: "))
            add_student(name, age, course, marks)

        elif choice == "2":
            students = view_students()
            if not students:
                print("No students found.")
            else:
                print("\nID | Name | Age | Course | Marks")
                print("-" * 40)
                for s in students:
                    print(f"{s[0]} | {s[1]} | {s[2]} | {s[3]} | {s[4]}")

        elif choice == "3":
            sid = int(input("Enter Student ID to delete: "))
            delete_student(sid)

        elif choice == "4":
            sid = int(input("Enter Student ID to search: "))
            student = search_student(sid)
            if student:
                print(f"\nID: {student[0]} | Name: {student[1]} | Age: {student[2]} | Course: {student[3]} | Marks: {student[4]}")
            else:
                print("Student not found.")

        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()