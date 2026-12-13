tasks = []

while True:
    print("\n--- My To-Do List ---")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Delete Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("\nYour Tasks:")
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")

    elif choice == "3":
        num = int(input("Enter task number to delete: "))
        tasks.pop(num - 1)
        print("Task deleted!")

    elif choice == "4":
        print("Bye Kavya! Good job!")
        break

    else:
        print("Please enter 1, 2, 3 or 4")
