class Student:
    def __init__(self, student_id, name, grade):
        self.__student_id = student_id
        self.__name = name
        self.__grade = grade

    # Getters
    def get_id(self):
        return self.__student_id

    def get_name(self):
        return self.__name

    def get_grade(self):
        return self.__grade

    # Setters
    def set_name(self, name):
        self.__name = name

    def set_grade(self, grade):
        self.__grade = grade

    def display(self):
        print(f"ID: {self.__student_id}")
        print(f"Name: {self.__name}")
        print(f"Grade: {self.__grade}")
        print("-" * 30)

    def to_file(self):
        return f"{self.__student_id},{self.__name},{self.__grade}\n"