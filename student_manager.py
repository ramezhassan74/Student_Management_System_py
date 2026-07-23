from student import Student

class StudentManager:

    def __init__(self):
        self.students = []

    # ---------------- Add Student ----------------

    def add_student(self):

        try:
            student_id = int(input("Enter Student ID: "))

            for student in self.students:
                if student.get_id() == student_id:
                    print("Student ID already exists.")
                    return

            name = input("Enter Student Name: ")

            grade = float(input("Enter Student Grade: "))

            if grade < 0 or grade > 100:
                print("Grade must be between 0 and 100.")
                return

            new_student = Student(student_id, name, grade)
            self.students.append(new_student)

            print("Student added successfully.")

        except ValueError:
            print("Invalid input.")

    # ---------------- Display Students ----------------

    def display_students(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        print("\nStudents List")
        print("-" * 40)

        for student in self.students:
            student.display()

    # ---------------- Search Student ----------------

    def search_student(self):

        try:

            student_id = int(input("Enter Student ID: "))

            for student in self.students:

                if student.get_id() == student_id:
                    print("\nStudent Found\n")
                    student.display()
                    return

            print("Student not found.")

        except ValueError:
            print("Invalid ID.")

    # ---------------- Delete Student ----------------

    def delete_student(self):

        try:

            student_id = int(input("Enter Student ID: "))

            for student in self.students:

                if student.get_id() == student_id:
                    self.students.remove(student)
                    print("Student deleted successfully.")
                    return

            print("Student not found.")

        except ValueError:
            print("Invalid ID.")

    # ---------------- Update Student ----------------

    def update_student(self):

        try:

            student_id = int(input("Enter Student ID: "))

            for student in self.students:

                if student.get_id() == student_id:

                    new_name = input("Enter New Name: ")

                    new_grade = float(input("Enter New Grade: "))

                    if new_grade < 0 or new_grade > 100:
                        print("Invalid Grade.")
                        return

                    student.set_name(new_name)
                    student.set_grade(new_grade)

                    print("Student updated successfully.")
                    return

            print("Student not found.")

        except ValueError:
            print("Invalid input.")

    # ---------------- Sort by ID ----------------

    def sort_by_id(self):

        self.students.sort(key=lambda student: student.get_id())

        print("Students sorted by ID.")

    # ---------------- Sort by Name ----------------

    def sort_by_name(self):

        self.students.sort(key=lambda student: student.get_name().lower())

        print("Students sorted by Name.")

    # ---------------- Sort by Grade ----------------

    def sort_by_grade(self):

        self.students.sort(key=lambda student: student.get_grade(), reverse=True)

        print("Students sorted by Grade.")

    # ---------------- Highest Grade ----------------

    def highest_grade(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        highest = self.students[0]

        for student in self.students:

            if student.get_grade() > highest.get_grade():
                highest = student

        print("\nHighest Grade Student")
        highest.display()

    # ---------------- Average Grade ----------------

    def average_grade(self):

        if len(self.students) == 0:
            print("No students found.")
            return

        total = 0

        for student in self.students:
            total += student.get_grade()

        average = total / len(self.students)

        print(f"Average Grade = {average:.2f}")

    # ---------------- Save to File ----------------

    def save_to_file(self):

        try:

            file = open("students.txt", "w")

            for student in self.students:
                file.write(student.to_file())

            file.close()

            print("Data saved successfully.")

        except Exception:
            print("Error while saving data.")

    # ---------------- Load From File ----------------

    def load_from_file(self):

        try:

            file = open("students.txt", "r")

            for line in file:

                data = line.strip().split(",")

                if len(data) == 3:

                    student = Student(
                        int(data[0]),
                        data[1],
                        float(data[2])
                    )

                    self.students.append(student)

            file.close()

        except FileNotFoundError:
            pass