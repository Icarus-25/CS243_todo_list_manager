# To-Do List Manager

## Description
A simple command-line To-Do List Manager that allows users to add, view, complete, un-complete, and delete tasks. Tasks are stored in a plain text file within the project directory, making it lightweight and easy to use across platforms.

## Features
- Add new tasks to a persistent task list
- View all tasks with status indicators
- Mark tasks as done
- Mark tasks as not done (undo)
- Delete tasks by index
- Interactive Command Line menu for easy navigation

## Installation
1. Clone the repository from Github https://github.com/Icarus-25/CS243_todo_list_manager.git
2. 	Ensure Python 3.x is installed
```
python --version
```
3. 	(Optional) Create a virtual environment:
```
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```
4. 	Run the project

## Usage
Run the project from the root.
```
python src/todo.py # Using GitBash: winpty python src/todo.py
```

Then follow the interactive menu:
```
1. Add       # Add a new task to the list
2. View      # View the todo list
3. Done      # Mark a task as Done
4. Not Done  # Undo a task
5. Delete    # Delete a task from the list
6. Exit      # Exit the program
```

## Technologies Used
• 	Python 3.x

• 	Standard Library only (no external dependencies)
## Development Process
- What worked well?

Initially building the project, creating the functions and commiting them with git worked very well.
- What was challenging?

Over time, I had to update the code for different functions and having to commit the minimal changes was a bit challenging, specially towards the end of the project.
- How did Git help your workflow?

It helped me keep track of what I did already, and compare it with the project initial layout and functional milestones that were stablished initially.