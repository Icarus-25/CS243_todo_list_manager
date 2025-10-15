def add_task(task):
    with open('data/tasks.txt', 'a') as f:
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
def delete_task(index, filepath='data/tasks.txt'):
    with open(filepath, 'r') as f:
        tasks = f.readlines()
    if 0 <= index < len(tasks):
        del tasks[index]
        with open(filepath, 'w') as f:
            f.writelines(tasks)
