
from student import Student, EngineeringStudent
from file_manager import save_students, load_students


def display_student_info(student):
    print("\n----- STUDENT DETAILS -----")
    print("Name:", student.get_name())
    print("Roll No:", student.get_roll_no())
    print("Marks:", student.get_marks())
    print("Average:", student.average())

    if isinstance(student, EngineeringStudent):
        print("Branch:", student.get_branch())


def add_student(students):
    try:
        name = input("Enter name: ")
        roll_no = int(input("Enter roll number: "))

        phy = float(input("Enter Physics marks: "))
        chem = float(input("Enter Chemistry marks: "))
        maths = float(input("Enter Maths marks: "))

        for mark in [phy, chem, maths]:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

        branch = input("Enter branch: ")

        student = EngineeringStudent(
            name, roll_no, phy, chem, maths, branch
        )

        students.append(student)
        print("Student added successfully!")

    except ValueError as e:
        print("Invalid input:", e)


def display_all(students):
    if not students:
        print("No student records available.")
        return

    for student in students:
        display_student_info(student)


def search_student(students):
    try:
        roll_no = int(input("Enter roll number to search: "))

        for student in students:
            if student.get_roll_no() == roll_no:
                display_student_info(student)
                return

        print("Student not found.")

    except ValueError:
        print("Please enter a valid roll number.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT RECORD MANAGER =====")
        print("1. Add Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Save Records")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            display_all(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            save_students(students)

        elif choice == "5":
            save_students(students)
            print("Thank you for using Student Record Manager!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
