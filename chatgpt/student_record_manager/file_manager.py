
from student import Student, EngineeringStudent


def save_students(students):
    try:
        with open("students.txt", "w") as file:
            for s in students:
                if isinstance(s, EngineeringStudent):
                    record = (
                        f"{s.get_name()},{s.get_roll_no()},"
                        f"{','.join(map(str, s.get_marks()))},"
                        f"{s.get_branch()}\n"
                    )
                    file.write(record)

        print("Records saved successfully!")

    except OSError as e:
        print("Error saving records:", e)


def load_students():
    students = []

    try:
        with open("students.txt", "r") as file:
            for line in file:
                try:
                    data = line.strip().split(",")

                    name = data[0]
                    roll_no = int(data[1])
                    phy = float(data[2])
                    chem = float(data[3])
                    maths = float(data[4])
                    branch = data[5]

                    student = EngineeringStudent(
                        name, roll_no, phy, chem, maths, branch
                    )

                    students.append(student)

                except (ValueError, IndexError):
                    print("Skipping an invalid record:", line.strip())

    except FileNotFoundError:
        print("No previous records found. Starting fresh.")

    except OSError as e:
        print("Error loading records:", e)

    return students
