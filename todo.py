import os

# File to store tasks
TODO_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from tasks.txt file (if exists)."""
    tasks = []
    if os.path.exists(TODO_FILE):
        with open(TODO_FILE, "r") as f:
            for line in f:
                tasks.append(line.strip())
    return tasks

def save_tasks(tasks):
    """Save tasks to tasks.txt file."""
    with open(TODO_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def add_task(tasks):
    """Add a new task to the list."""
    task = input("Enter the task to add: ")
    tasks.append(task)
    save_tasks(tasks)
    print(f"Task '{task}' added successfully!")

def view_tasks(tasks):
    """Display all tasks."""
    if not tasks:
        print("\nNo tasks in the list.\n")
        return
    print("\n--- Your To-Do List ---")
    for i, task in enumerate(tasks, start=1):
        print(f"{i}. {task}")
    print()

def remove_task(tasks):
    """Remove a task by its number."""
    view_tasks(tasks)
    if not tasks:
        return
    try:
        task_num = int(input("Enter the number of the task to remove: "))
        if 1 <= task_num <= len(tasks):
            removed_task = tasks.pop(task_num - 1)
            save_tasks(tasks)
            print(f"Task '{removed_task}' removed successfully!")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please enter a valid number.")

def main():
    """Main menu for the To-Do List app."""
    tasks = load_tasks()

    while True:
        print("\n--- To-Do List Menu ---")
        print("1. View tasks")
        print("2. Add a task")
        print("3. Remove a task")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            view_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            remove_task(tasks)
        elif choice == "4":
            print("Exiting... Your tasks are saved in tasks.txt.")
            break
        else:
            print("Invalid choice! Please enter 1-4.")

if __name__ == "__main__":
    main()
