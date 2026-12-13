
def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())
    except FileNotFoundError:
        print("No saved tasks found.")
    return tasks
def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added successfully!")
def view_tasks(tasks):
    print("\nMy To-Do List:")
    if len(tasks) == 0:
        print("No tasks available.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(index, ".", task)
def remove_task(tasks):
    view_tasks(tasks)
    if len(tasks) == 0:
        return
    try:
        task_number = int(input("Enter task number to remove: "))
        if 1 <= task_number <= len(tasks):
            removed_task = tasks.pop(task_number - 1)
            print(removed_task, "removed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")
def save_tasks(tasks):
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")
    print("Tasks saved successfully!")
my_tasks = load_tasks()
while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task(my_tasks)
        save_tasks(my_tasks)
    elif choice == "2":
        view_tasks(my_tasks)
    elif choice == "3":
        remove_task(my_tasks)
        save_tasks(my_tasks)
    elif choice == "4":
        save_tasks(my_tasks)
        print("Thank you for using the To-Do List!")
        break
    else:
        print("Invalid choice. Please try again.")
