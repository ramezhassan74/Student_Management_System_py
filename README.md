# 🎓 Student Management System

A simple command-line application built with **Python** to manage student records. The system supports adding, searching, updating, deleting, sorting students, and persisting data to a text file.

---

## 📁 Project Structure

```
Student_Management_System_py/
│
├── main.py              # Entry point – runs the main menu loop
├── student.py           # Student class (OOP model with encapsulation)
├── student_manager.py   # StudentManager class (all business logic)
├── students.txt         # Auto-generated file to store student data
└── README.md            # Project documentation
```

---

## ⚙️ Features

| # | Feature              | Description                                      |
|---|----------------------|--------------------------------------------------|
| 1 | Add Student          | Add a new student with ID, name, and grade       |
| 2 | Display Students     | List all stored students                         |
| 3 | Search Student       | Find a student by their ID                       |
| 4 | Update Student       | Edit name or grade of an existing student        |
| 5 | Delete Student       | Remove a student by ID                           |
| 6 | Sort by ID           | Sort the student list by ID                      |
| 7 | Sort by Name         | Sort alphabetically by name                      |
| 8 | Sort by Grade        | Sort by grade (highest first)                    |
| 9 | Highest Grade        | Display the student with the highest grade       |
|10 | Average Grade        | Calculate and display the average grade          |
|11 | Save Data            | Manually save all records to students.txt        |
|12 | Exit                 | Save and exit the program                        |

---

## 🧱 OOP Concepts Used

- **Encapsulation** – Student attributes (student_id, name, grade) are private and accessed via getters/setters.
- **Classes and Objects** – Student class represents a single student; StudentManager handles the collection.
- **File I/O** – Data is persisted across sessions using a plain text file (students.txt).
- **Exception Handling** – Input errors and file errors are handled gracefully with try/except.

---

## 🚀 How to Run

Make sure you have **Python 3** installed, then run:

```bash
python main.py
```

> Data is automatically loaded from students.txt when the program starts, and saved when you exit or choose option 11.

---

## 📋 Data Format (students.txt)

Each line stores one student in this format:

```
ID,Name,Grade
```

**Example:**
```
1,Ahmed Ali,85.5
2,Sara Mohamed,92.0
3,Omar Hassan,78.0
```

---

## 💡 Example Usage

```
========================================
     STUDENT MANAGEMENT SYSTEM
========================================
1. Add Student
2. Display Students
...
12. Exit
========================================
Enter your choice: 1

Enter Student ID: 101
Enter Student Name: Ahmed Ali
Enter Student Grade: 88.5
Student added successfully.
```

---

## 🛠️ Requirements

- Python 3.x
- No external libraries needed (uses only built-in Python)

---

## 👨‍💻 Author

> Developed as part of the **Axis ML Course** – Python OOP Project.
