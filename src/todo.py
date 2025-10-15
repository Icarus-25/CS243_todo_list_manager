def add_task(task):
    with open('data/tasks.txt', 'a') as f:
        f.write(f"[ ] {task}\n")
def list_tasks(filepath=data/tasks.txt):
    try:
        with open(filepath, r) as f:
            for i, line in enumerate(f, 1):
                print(f"{i}. {line.strip()}")
    except FileNotFoundError:
        print("No tasks found.")