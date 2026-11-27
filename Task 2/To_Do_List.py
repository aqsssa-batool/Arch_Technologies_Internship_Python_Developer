
tasks = []
total_tasks = 0
completed_tasks = 0

def add_task():
    global total_tasks

    task = input("Enter your task: ")
    tasks.append({"task": task, "completed": False})
    total_tasks += 1

    print("Task added successfully!")

def view_tasks():
    if not tasks:
        print("Your To-Do List is empty!")
    else:
        print("\n----- YOUR TASKS -----")

        for i, task in enumerate(tasks, start=1):
            if task["completed"]:
                status = "Completed"
            else:
                status = "Pending"

            print(f"{i}. {task['task']} - {status}")

def complete_task():
    global completed_tasks

    view_tasks()

    if tasks:
        number = int(input("Enter task number to complete: "))

        if 1 <= number <= len(tasks):
            if not tasks[number - 1]["completed"]:
                tasks[number - 1]["completed"] = True
                completed_tasks += 1
                print("Task marked as completed!")
            else:
                print("Task is already completed!")
        else:
            print("Invalid task number!")

def remove_completed():
    global tasks

    tasks = [task for task in tasks if not task["completed"]]

    print("Completed tasks removed successfully!")

def show_progress():
    if total_tasks == 0:
        print("No tasks added yet!")
        return

    percentage = (completed_tasks / total_tasks) * 100

    filled = int(percentage / 5)
    bar = "#" * filled + "-" * (20 - filled)

    print(f"\nProgress: [{bar}] {percentage:.1f}%")

while True:

    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task as Completed")
    print("4. Remove Completed Tasks")
    print("5. Show Progress")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_task()

    elif choice == "2":
        view_tasks()

    elif choice == "3":
        complete_task()

    elif choice == "4":
        remove_completed()

    elif choice == "5":
        show_progress()

    elif choice == "6":
        print("Thank you for using To-Do List!")
        break

    else:
        print("Invalid choice! Please try again.")
