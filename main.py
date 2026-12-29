subjects = []
tasks = []

while True:
    print("\n===== STUDENT STUDY TRACKER =====")
    print("1. Add Subject")
    print("2. View Subjects")
    print("3. Add Study Task")
    print("4. View Study Tasks")
    print("5. Mark Task as Completed")
    print("6. Exit")
    print("7. View Study Progress")

    choice = input("Enter your choice: ")

    if choice == "1":
        subject = input("Enter subject name: ")
        subjects.append(subject)
        print("Subject added successfully!")

    elif choice == "2":
        print("\nYour Subjects:")
        for subject in subjects:
            print(subject)

    elif choice == "3":
        task = input("Enter your study task: ")
        tasks.append({"name": task, "completed": False})
        print("Task added successfully!")

    elif choice == "4":
        print("\nYour Study Tasks:")
        for task in tasks:
            status = "Completed" if task["completed"] else "Pending"
            print(task["name"], "-", status)

    elif choice == "5":
        for i, task in enumerate(tasks):
            print(i + 1, task["name"])

        number = int(input("Enter task number: "))

        if 1 <= number <= len(tasks):
            tasks[number - 1]["completed"] = True
            print("Task marked as completed!")
        else:
            print("Invalid task number!")
        

    elif choice == "7":
        completed = 0
        pending = 0

        for task in tasks:
            if task["completed"]:
                completed += 1
            else:
                pending += 1

        print("Completed Tasks:", completed)
        print("Pending Tasks:", pending)

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")