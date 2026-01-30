print("\n\t--- Student Marks Manager ---\n\n")

students = {}

while True:
    print("\n1. Add Student")
    print("2. Search Student")
    print("3. Update marks")
    print("4. Delete Student")
    print("5. Display All students")
    print("6. Exit")

    try:
        choice = int(input("\nEnter your choice: "))
    except:
        print("error! Enter valid number.")
        continue

    if choice not in (1, 2, 3, 4, 5, 6):
        print("Plese enter between (1-6)")
        continue

    #1. Add student
    if choice == 1:
        name = input("Enter name: ").strip().capitalize()
        marks = float(input("Enter marks: "))
        students[name] = marks
        print("Student added successfully!")

    #2. Search Student
    elif choice == 2:
        name = input("Enter name to search: ").strip().capitalize()
        if name in students:
            print(f"{name}'s marks: {students[name]}")
        else:
            print("Student not found.")

    #3. update Marks
    elif choice == 3:
        name = input("Enter name to update: ").strip().capitalize()
        if name in students:
            marks = float(input("Enter new marks: "))
            students[name] = marks
            print("Marks updated!")
        else:
            print("Student not found.")

    #4. Delete Student
    elif choice == 4:
        name = input("Enter name to delete: ").strip().capitalize()
        removed = students.pop(name, None)
        if removed is not None:
            print("Student deleted.")
        else:
            print("Student not found.")
        
    #5. Display All students
    elif choice == 5:
        print("\n--- All students ---")
        for name, marks in students.items():
            print(f"{name}: {marks}")
        
    #6. Exit
    elif choice == 6:
        print("\n\t--- Thanks for using this program\n\n")
        break

    else:
        print("Invalid choice. Try again.")
