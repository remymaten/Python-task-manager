import json
import os
from datetime import datetime


def save_tasks(tasks, filename):
    """Save the current task list to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(tasks, file, indent=4)


def main():
    my_tasks = []
    filename = "tasks.json"

    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as file:
            my_tasks = json.load(file)

    while True:
        print("\n================================")
        print("       TASK MANAGEMENT SYSTEM")
        print("================================")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            description = input("Enter task description: ")

            if description.strip() == "":
                print("Task description cannot be empty.")
            else:
                # Use the highest existing ID to avoid duplicates after deletion.
                next_id = max((task["id"] for task in my_tasks), default=0) + 1

                task = {
                    "id": next_id,
                    "description": description.strip(),
                    "status": "Pending",
                    "date_created": datetime.now().strftime("%Y-%m-%d")
                }

                my_tasks.append(task)
                save_tasks(my_tasks, filename)
                print("Task added successfully.")

        elif choice == "2":
            print("\n===== YOUR TASKS =====")

            if not my_tasks:
                print("No tasks available.")
            else:
                for task in my_tasks:
                    print(f"ID: {task['id']}")
                    print(f"Description: {task['description']}")
                    print(f"Status: {task['status']}")
                    print(f"Date Created: {task['date_created']}")
                    print("----------------------")

        elif choice == "3":
            task_id = input("Enter the ID of the task to mark as completed: ")

            try:
                task_id = int(task_id)
                for task in my_tasks:
                    if task["id"] == task_id:
                        task["status"] = "Completed"
                        save_tasks(my_tasks, filename)
                        print("Task marked as completed.")
                        break
                else:
                    print("Task not found.")
            except ValueError:
                print("Invalid task ID. Please enter a number.")

        elif choice == "4":
            task_id = input("Enter the ID of the task to delete: ")

            try:
                task_id = int(task_id)
                for task in my_tasks:
                    if task["id"] == task_id:
                        my_tasks.remove(task)
                        save_tasks(my_tasks, filename)
                        print("Task deleted successfully.")
                        break
                else:
                    print("Task not found.")
            except ValueError:
                print("Invalid task ID. Please enter a number.")

        elif choice == "5":
            print("Exiting application...")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
