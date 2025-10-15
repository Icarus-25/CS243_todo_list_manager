# Git Workflow Documentation

## Repository Setup
I initialized the repository using `git init` from the root of my project folder. 
I created a `.gitignore` file to exclude compiled files, cache folders, and task data. 
After staging all initial files with `git add .`, I made an initial commit.
Later, I connected the local repo to GitHub using `git remote add origin` and pushed the code with `git push -u origin main`.

## Commit History Summary
```
6362cb7 (HEAD -> master, origin/master) Add git_workflow.md file for documentation
7ebe9b3 Update README.md on how to run project on GitBash
c09b92f Update the README.md with more details about the project
1864f85 Fix user menu to display options correctly
bf37412 Stop tracking tasks.txt; now correctly being ignored via .gitignore
c41b043 Update .gitignore to exclude the tasks.txt file
be5b301 Add .gitignore to exclude cache, compiled files, and data
b230a6d Add Mark not done function
30d790e Add main interface of the program to be displayed to user and executed
986e5b2 Fix issues to open the filepath correctly for the list of tasks
df6bb70 Add function to delete a tasks from the todo list
9a8742e Add function to mark a task as done
d1322b0 Add function to display tasks in todo list
18aaacd Add function to add task in todo list
194c794 Initial commit with project structure
```
## Most Challenging Commit
The most challenging commit was `30d790e` when adding the user interface and support all task actions. I had to carefully handle the code for correctly user input, indexing, and error conditions. I had to test each feature interactively and make sure the menu remained intuitive and safe, especially when marking or deleting tasks by index.

## What I Learned
Using Git helped me break the project into different steps and plan a layout that I could follow to track it. I also learned how to write meaningful commit messages that explains what I did. While working on it, it also helped me figure out what to do in case I make a mistake and have to update something in the project. It also taught me how to undo mistakes safely using `git rm --cached` when `.gitignore` wasn’t working as expected.

## Commands I Used Most
1. `git add .` to stage all changes through the project before committing
2. `git commit -m "message"` used it to document each feature or update in the project after being staged
3. `git status` I used it to confirm the status of the project and if changes had to be commited. Mostly after coding a feature