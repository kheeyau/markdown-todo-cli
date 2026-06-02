import sys
import os

FILENAME = "tasks.md"

def load_tasks():
    """Reads tasks from the Markdown file."""
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return [line.strip() for line in f.readlines() if line.strip()]

def save_tasks(tasks):
    """Saves tasks back to the Markdown file."""
    with open(FILENAME, "w") as f:
        for task in tasks:
            f.write(f"{task}\n")

def list_tasks():
    """Displays tasks cleanly in the terminal."""
    tasks = load_tasks()
    if not tasks:
        print("No tasks found! Add one using: python todo.py add 'your task'")
        return
    print("\n--- Current Todo List ---")
    for i, task in enumerate(tasks, 1):
        print(f"{i}. {task}")
    print("-------------------------\n")

def add_task(text):
    """Adds a new uncompleted task in Markdown format."""
    tasks = load_tasks()
    new_task = f"- [ ] {text}"
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"Added: {text}")

def complete_task(index):
    """Marks a specific task as completed [x]."""
    tasks = load_tasks()
    try:
        idx = int(index) - 1
        if 0 <= idx < len(tasks):
            if "- [ ]" in tasks[idx]:
                tasks[idx] = tasks[idx].replace("- [ ]", "- [x]")
                save_tasks(tasks)
                print(f"Marked task {index} as complete!")
            else:
                print("Task is already completed.")
        else:
            print("Invalid task number.")
    except ValueError:
        print("Please provide a valid task number.")

def print_help():
    print("""
Usage:
  python todo.py list         - Show all tasks
  python todo.py add "task"   - Add a new task
  python todo.py done [num]   - Mark task number as done
    """)

def main():
    if len(sys.argv) < 2:
        print_help()
        return

    command = sys.argv[1].lower()

    if command == "list":
        list_tasks()
    elif command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide task text. Example: python todo.py add 'Fix login bug'")
        else:
            add_task(sys.argv[2])
    elif command == "done":
        if len(sys.argv) < 3:
            print("Error: Please provide the task number. Example: python todo.py done 1")
        else:
            complete_task(sys.argv[2])
    else:
        print_help()

if __name__ == "__main__":
    main()