import json
from datetime import datetime

try:
    with open("data.json", "r") as f:
        tasks = json.load(f)
except (FileNotFoundError, json.JSONDecodeError):
    tasks = []


def upload_js():
    with open("data.json", "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=4, ensure_ascii=False)


def add_task():
    u_task = input("Enter new task: ").capitalize()
    while True:
        u_priority = input("Priority (low/medium/high): ").capitalize()
        if u_priority in ["Low", "Medium", "High"]:
            break
        print("Invalid priority. Try again.")
    tasks.append(
        {
            "task": u_task,
            "priority": u_priority,
            "createdAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "status": "Pending",
            "updatedAt": None,
        }
    )
    print("Task added successfully.\n")
    upload_js()


def show_task(tasks):
    if not tasks:
        print("No task found to show.")
        return
    else:
        for index, task in enumerate(tasks, 1):
            print(f"""{index})
Task: {task["task"]}
Priority: {task["priority"]}
Created at: {task["createdAt"]}
Status: {task["status"]}
Updated: {task["updatedAt"]}
----------------------""")


def remove_task():
    if not tasks:
        print("No task found to remove.")
        return
    else:
        try:
            u_remove = int(input("Enter number of the task to remove it:")) - 1
        except ValueError:
            print("Invalid input.")
        if 0 <= u_remove < len(tasks):
            tasks.pop(u_remove)
            print("Task removed.\n")
            upload_js()


def change_status():
    show_task(tasks)
    if not tasks:
        return
    else:
        try:
            num_change = int(input("Enter the number to change the status: ")) - 1
        except ValueError:
            print("Invalid input.")
            return
        if 0 <= num_change < len(tasks):
            tasks[num_change]["status"] = "Done"
            tasks[num_change]["updatedAt"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            upload_js()
            print("Status updated successfully.")
        else:
            print("Invalid task number.")


while True:
    print("***MENU***")
    print("""
1) Add task
2) Show tasks
3) Remove task
4) Change status
5) Exit
""")
    user_choice = input("Enter a number: ")

    if user_choice == "1":
        add_task()
    elif user_choice == "2":
        show_task(tasks)
    elif user_choice == "3":
        remove_task()
    elif user_choice == "4":
        change_status()
    elif user_choice == "5":
        break
    else:
        print("Please enter valid number!")
