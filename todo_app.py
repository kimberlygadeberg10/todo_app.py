# ---------------------------------------
# To-Do List Application
# SE Foundations Module Project
#
# Author: Kimberly Gadeberg
# Description:
# A command-line To-Do List application
# where users can add, view, and remove tasks.
# ---------------------------------------

# List to store tasks
tasks = []

def show_menu():
    """Display the main menu options to the user."""
    print("\n=== To-Do List Menu ===")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

def view_tasks():
    """Display all tasks in the task list."""
    print("\nYour Tasks:")
    if len(tasks) == 0:
        print("No tasks yet.")
    else:
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")

def add_task():
    """Prompt the user to add a new task."""
    task = input("Enter a new task: ")
    tasks.append(task)
    print("Task added successfully!")

def remove_task():
    """Prompt the user to remove a task, with full error handling."""
    if len(tasks) == 0:
        print("There are no tasks to remove.")
        return

    print("\nYour Tasks:")
    for index, task in enumerate(tasks, start=1):
        print(f"{index}. {task}")

    try:
        task_number = int(input("Enter the number of the task to remove: "))
        if task_number < 1 or task_number > len(tasks):
            print("That task number does not exist.")
        else:
            removed_task = tasks.pop(task_number - 1)
    except ValueError:
        print("Invalid input. Please enter a number.")
    else:
        print(f"Task '{removed_task}' removed successfully!")
    finally:
        print("Returning to main menu.")

# Main program loop
while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        view_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please select 1-4.")