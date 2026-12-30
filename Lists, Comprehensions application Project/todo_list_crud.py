#List to store tasks
tasks = []

#function to add tasks
def add_task():
    task = input("Enter Task: ")
    tasks.append(task)
    print("Task added successfully!")

#function for viewing tasks
def view_tasks():
    if len(tasks) == 0:
        print("Your task list is empty!")
    else:
        print("\n=========Your Tasks========")
        for i in range(len(tasks)):
            print(f"{i+1}. {tasks[i]}")

#update tasks
def update_task():
    view_task()

    if len(tasks)> 0:
        task_number = int(input("Enter task number to update: "))
        if task_number>=1 and task_number<= len(tasks):
            new_task = input("Enter new task: ")
            tasks[task_number - 1] = new_task
            print("Task added Successfully!")
        else:
            print("Invalid task number!")

# Function to delete a task
def delete_task():
    view_tasks()
    if len(tasks) > 0:
        task_number = int(input("Enter task number to delete: "))
        if task_number >= 1 and task_number <= len(tasks):
            tasks.pop(task_number - 1)
            print("Task deleted successfully!")
        else:
            print("Invalid task number!")


# Main application loop
while True:
    print("\n========== TO-DO LIST APPLICATION ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Exit")
    choice = input("Enter your choice: ")
    if choice == "1":
        add_task()
    elif choice == "2":
        view_tasks()
    elif choice == "3":
        update_task()
    elif choice == "4":
        delete_task()
    elif choice == "5":
        print("Thank you for using To-Do List!")
        break
    else:
        print("Invalid choice! Please try again.")
