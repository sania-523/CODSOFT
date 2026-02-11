import os
FILE_NAME = "tasks.txt"
def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return file.read().splitlines()
    return []
def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for task in tasks:
            file.write(task + "\n")
tasks = load_tasks()
def show_tasks():
    if not tasks:
        print("No tasks available.")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")
while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Delete Task")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == '1':
        task = input("Enter new task: ")
        tasks.append(task)
        save_tasks(tasks)
        print("Task added successfully!")
    elif choice == '2':
        show_tasks()
    elif choice == '3':
        show_tasks()
        try:
            task_num = int(input("Enter task number to delete: "))
            tasks.pop(task_num - 1)
            save_tasks(tasks)
            print("Task deleted successfully!")
        except:
            print("Invalid task number!")
    elif choice == '4':
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")
