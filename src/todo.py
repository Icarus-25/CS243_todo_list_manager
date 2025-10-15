def add_task(task):
    with open('data/tasks.txt', 'a') as f:
        f.write(f"[ ] {task}\n")