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
        print("\nYour Task:")
        
        # Check if the task list is empty
        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            # Loop through tasks and display them with numbers
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")

    elif choice == "2":
        # Ask the user to enter a task
        task = input("Enter a new task:")
        
        # Add the task to the list
        tasks.append(task)
        
        print("Task added succeddfully!")

    elif choice == "3":
       # Check if there are tasks to remove
       if len(tasks) == 0:
           print("No yasks to remove.")
           
       else:
           print("\nYour tasks:")
           
           # Display all tasks with numbers
           for index, task in enumerate(tasks, start=1):
               print(f"{index}. {tasks}")
               
               # Ask the user which task to remove
               task_number = int(input("Enter the nuumber of the task to remove: "))
               
               # Remove the selected task
               removed_task = tasks.pop(task_number - 1)
               print(f"Task '{removed_task}' removed.")

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice. Please select 1-4.")