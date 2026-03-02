tasks = []

while True:
    print("1. Add task")
    print("2. Show tasks")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        task = input("Enter task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == "2":
        print("Your Tasks:")
        for t in tasks:
            print("-", t)

    elif choice == "3":
        break

    else:
        print("Invalid choice")
1