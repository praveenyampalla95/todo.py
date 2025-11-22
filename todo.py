import json
import os

FILE_NAME = "tasks.json"

def load_tasks():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        json.dump(tasks, file, indent=4)

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks available.")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, 1):
        status = "✔ Completed" if task["completed"] else "⏳ Pending"
        print(f"{i}. {task['task']}   [{status}]")

def add_task(tasks):
    task_name = input("\nEnter new task: ")
    tasks.append({"task": task_name, "completed": False})
    save_tasks(tasks)
    print("Task added!")

def update_task(tasks):
    show_tasks(tasks)
    num = int(input("\nEnter task number to update: "))
    if num < 1 or num > len(tasks):
        print("Invalid number!")
        return
    new_name = input("Enter new task name: ")
    tasks[num - 1]["task"] = new_name
    save_tasks(tasks)
    print("Task updated!")

def complete_task(tasks):
    show_tasks(tasks)
    num = int(input("\nEnter task number to mark completed: "))
    if num < 1 or num > len(tasks):
        print("Invalid number!")
        return
    tasks[num - 1]["completed"] = True
    save_tasks(tasks)
    print("Task completed!")

def delete_task(tasks):
    show_tasks(tasks)
    num = int(input("\nEnter task number to delete: "))
    if num < 1 or num > len(tasks):
        print("Invalid number!")
        return
    tasks.pop(num - 1)
    save_tasks(tasks)
    print("Task deleted!")

def main():
    tasks = load_tasks()
    while True:
        print("\n===== TO-DO LIST MENU =====")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Complete Task")
        print("5. Delete Task")
        print("6. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            update_task(tasks)
        elif choice == "4":
            complete_task(tasks)
        elif choice == "5":
            delete_task(tasks)
        elif choice == "6":
            print("\nGoodbye!")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
