# ---------------------------------------
# To-Do List Application
# SE Foundations Module Project
#
# Author: Kimberly Gadeberg
# Description:
# A command-line To-Do List application
# where users can add, view, and remove tasks.
# ---------------------------------------

# List that will store all tasks
tasks = []

# Function to display the menu
def show_menu():
    print("\nTo-Do List Menu")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")

# Main program loop
while True:
    show_menu()

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        print("Viewing tasks...")

    elif choice == "2":
        print("Adding a task...")

    elif choice == "3":
        print("Removing a task...")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please select 1-4.")