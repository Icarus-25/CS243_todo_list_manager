def add_task(task):
    with open('data/tasks.txt', "a") as f:
        f.write(f"[ ] {task}\n")
def list_tasks(filepath='data/tasks.txt'):
    try:
        with open(filepath, "r") as f:
            for i, line in enumerate(f, 1):
                print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("No tasks found.")
def mark_done(index, filepath='data/tasks.txt'):
    with open(filepath, 'r') as f:
        tasks = f.readlines()
    if 0 <= index < len(tasks):
        tasks[index] = tasks[index].replace("[ ]", "[x]")
        with open(filepath, 'w') as f:
            f.writelines(tasks)
def mark_not_done(index, filepath='data/tasks.txt'):
    with open(filepath, 'r') as f:
        tasks = f.readlines()
    if 0 <= index < len(tasks):
        tasks[index] = tasks[index].replace("[x]", "[ ]")
        with open(filepath, 'w') as f:
            f.writelines(tasks)
def delete_task(index, filepath='data/tasks.txt'):
    with open(filepath, 'r') as f:
        tasks = f.readlines()
    if 0 <= index < len(tasks):
        del tasks[index]
        with open(filepath, 'w') as f:
            f.writelines(tasks)
if __name__ == "__main__":
    while True:
        print("\n1. Add  2. View  3. Mark Done  4. Mark Not Done  5.Delete  6. Exit")
        choice = input("What would you like to do now? Select an option: ")
        if choice == '1':
            add_task(input("Enter task: "))
        elif choice == '2':
            list_tasks()
        elif choice == '3':
            mark_done(int(input("Task number to mark done: ")) - 1)
        elif choice == '4':
            mark_not_done(int(input("Task number to mark not done: ")) - 1)
        elif choice == '5':
            delete_task(int(input("Task number to delete: ")) - 1)
        elif choice == '6':
            break