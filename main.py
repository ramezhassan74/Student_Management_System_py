from student_manager import StudentManager

manager = StudentManager()

# Load students from file when the program starts
manager.load_from_file()

while True:

    print("\n" + "=" * 40)
    print("     STUDENT MANAGEMENT SYSTEM")
    print("=" * 40)
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Sort by ID")
    print("7. Sort by Name")
    print("8. Sort by Grade")
    print("9. Highest Grade")
    print("10. Average Grade")
    print("11. Save Data")
    print("12. Exit")
    print("=" * 40)

    choice = input("Enter your choice: ")

    if choice == "1":
        manager.add_student()

    elif choice == "2":
        manager.display_students()

    elif choice == "3":
        manager.search_student()

    elif choice == "4":
        manager.update_student()

    elif choice == "5":
        manager.delete_student()

    elif choice == "6":
        manager.sort_by_id()

    elif choice == "7":
        manager.sort_by_name()

    elif choice == "8":
        manager.sort_by_grade()

    elif choice == "9":
        manager.highest_grade()

    elif choice == "10":
        manager.average_grade()

    elif choice == "11":
        manager.save_to_file()

    elif choice == "12":
        manager.save_to_file()
        print("Data saved successfully.")
        print("Thank you for using the Student Management System.")
        break

    else:
        print("Invalid choice. Please try again.")