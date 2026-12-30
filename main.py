
tasks = []

def add_task():
    task = input("Enter a task: ")

    if task.strip() == "":
        print("Task cannot be empty!")
    else:
        tasks.append({"task": task, "completed": False})
        print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        for i, task in enumerate(tasks, start=1):
            status = "Completed" if task["completed"] else "Pending"
            print(f"{i}. {task['task']} - {status}")

def delete_task():
    view_tasks()
    if tasks:
        try:
            number = int(input("Enter task number to delete: "))
            if 1 <= number <= len(tasks):
                tasks.pop(number - 1)
                print("Task deleted successfully!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

def complete_task():
    view_tasks()
    if tasks:
        try:
            number = int(input("Enter task number to complete: "))
            if 1 <= number <= len(tasks):
                tasks[number - 1]["completed"] = True
                print("Task completed!")
            else:
                print("Invalid task number.")
        except ValueError:
            print("Please enter a valid number.")

while True:
    print("\n--- TO-DO LIST MANAGER ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Complete Task")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        delete_task()
    elif choice == "4":
        complete_task()
    elif choice == "5":
        print("Exiting application.")
        break
    else:
        print("Invalid choice.")
