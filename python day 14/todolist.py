class TodoList:
    def __init__(self):
        """Load tasks when the program starts."""
        self.tasks = self.load_tasks()

    def load_tasks(self):
        """Load tasks from the file."""
        try:
            with open("tasks.txt", "r") as file:
                return [line.strip() for line in file.readlines()]
        except FileNotFoundError:
            return []

    def save_tasks(self):
        """Save all tasks into the file."""
        with open("tasks.txt", "w") as file:
            for task in self.tasks:
                file.write(task + "\n")

    def display(self):
        """Display all tasks."""
        if not self.tasks:
            print("\nNo tasks available.")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(self.tasks, start=1):
                print(f"{index}. {task}")

    def add(self):
        """Add a new task."""
        task = input("Enter the new task: ").strip()
        if task:
            self.tasks.append(task)
            print(f" Task '{task}' added successfully.")
        else:
            print(" Task cannot be empty.")

    def remove(self):
        """Remove a task by number."""
        self.display()
        if self.tasks:
            try:
                task_num = int(input("\nEnter the task number to remove: "))
                if 1 <= task_num <= len(self.tasks):
                    removed = self.tasks.pop(task_num - 1)
                    print(f"🗑️ Task '{removed}' removed successfully.")
                else:
                    print(" Invalid task number.")
            except ValueError:
                print(" Please enter a valid number.")

    def main(self):
        """Main program loop."""
        while True:
            print("\n=== Task Manager ===")
            print("1. View Tasks")
            print("2. Add Task")
            print("3. Remove Task")
            print("4. Exit")
            choice = input("Choose an option (1-4): ")

            if choice == "1":
                self.display()
            elif choice == "2":
                self.add()
            elif choice == "3":
                self.remove()
            elif choice == "4":
                self.save_tasks()
                print(" Tasks saved. Goodbye!")
                break
            else:
                print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    todo = TodoList()
    todo.main()
