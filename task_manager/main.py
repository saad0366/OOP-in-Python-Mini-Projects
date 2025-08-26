
# main.py
from task_manager import TaskManager
from utils import validate_date, validate_priority, display_tasks

def safe_input(prompt):
    try:
        return input(prompt).strip()
    except KeyboardInterrupt:
        print("\nInput interrupted. Exiting.")
        exit()

def main():
    manager = TaskManager()
    print("=== Welcome to Task Manager ===")

    username = safe_input("Enter your username: ")
    user = manager.register_user(username)

    while True:
        print("\nMenu:")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Mark Task as Done")
        print("4. Delete Task")
        print("5. Filter Tasks")
        print("6. Logout")

        choice = safe_input("Enter choice: ")

        if choice == "1":
            display_tasks(user.tasks)

        elif choice == "2":
            title = safe_input("Task Title: ")
            description = safe_input("Description: ")
            deadline = safe_input("Deadline (YYYY-MM-DD): ")
            while not validate_date(deadline):
                print("Invalid date format. Try again.")
                deadline = safe_input("Deadline (YYYY-MM-DD): ")
            priority = safe_input("Priority (Low/Medium/High): ").capitalize()
            while not validate_priority(priority):
                print("Invalid priority. Choose Low, Medium, or High.")
                priority = safe_input("Priority (Low/Medium/High): ").capitalize()

            manager.add_task(username, title, description, deadline, priority)
            print("Task added successfully!")

        elif choice == "3":
            display_tasks(user.tasks)
            task_id = safe_input("Enter Task ID to mark as done: ")
            task = user.get_task_by_id(task_id)
            if task:
                task.mark_done()
                manager.save_data()
                print("Task marked as done.")
            else:
                print("Invalid Task ID.")

        elif choice == "4":
            display_tasks(user.tasks)
            task_id = safe_input("Enter Task ID to delete: ")
            if user.delete_task_by_id(task_id):
                manager.save_data()
                print("Task deleted successfully.")
            else:
                print("Invalid Task ID.")

        elif choice == "5":
            print("\nFilter by:")
            print("1. Priority")
            print("2. Status")
            option = safe_input("Enter choice: ")
            if option == "1":
                level = safe_input("Enter priority (Low/Medium/High): ").capitalize()
                if not validate_priority(level):
                    print("Invalid priority.")
                    continue
                filtered = [t for t in user.tasks if t.priority == level]
                display_tasks(filtered)
            elif option == "2":
                status = safe_input("Enter status (Pending/Done): ").capitalize()
                if status not in ["Pending", "Done"]:
                    print("Invalid status.")
                    continue
                filtered = [t for t in user.tasks if t.status == status]
                display_tasks(filtered)
            else:
                print("Invalid choice.")

        elif choice == "6":
            print("Logging out...")
            break

        else:
            print("Invalid menu choice. Try again.")

if __name__ == "__main__":
    main()
