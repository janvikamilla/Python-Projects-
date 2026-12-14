
students = {}

while True:
    print("\n===== STUDENT GRADE MANAGER =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))
        students[name] = marks
        print("Student added successfully!")

    elif choice == "2":
        if not students:
            print("No student records found.")
        else:
            for name, marks in students.items():
                print(name, ":", marks)

    elif choice == "3":
        name = input("Enter student name: ")

        if name in students:
            print("Marks:", students[name])
        else:
            print("Student not found!")

    elif choice == "4":
        print("Thank you!")
        break

    else:
        print("Invalid choice!")
      
