import os

FILE = "tasks.txt"

def load_tasks():
    if not os.path.exists(FILE):
        return []
    with open(FILE, "r") as f:
        return f.read().splitlines()

def save_tasks(tasks):
    with open(FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

def show_tasks(tasks):
    if not tasks:
        print("No tasks yet!")
    else:
        for i, task in enumerate(tasks, 1):
            print(f"{i}. {task}")

tasks = load_tasks()

while True:
    print("\n1. View\n2. Add\n3. Delete\n4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        show_tasks(tasks)

    elif choice == "2":
        task = input("Enter task: ")
        tasks.append(task)
        save_tasks(tasks)

    elif choice == "3":
        show_tasks(tasks)
        num = int(input("Enter task number to delete: "))
        if 0 < num <= len(tasks):
            tasks.pop(num - 1)
            save_tasks(tasks)

    elif choice == "4":
        break