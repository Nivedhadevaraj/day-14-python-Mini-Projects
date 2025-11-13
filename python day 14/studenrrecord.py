import csv

class StudentManager:
    def __init__(self, filename="students.csv"):
        self.filename = filename

    def add_student(self):
        """Add a new student record."""
        name = input("Enter student name: ").strip()
        age = input("Enter student age: ").strip()
        grade = input("Enter student grade: ").strip()

        if name and age and grade:
            with open(self.filename, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([name, age, grade])
            print(f"✅ Student '{name}' added successfully.")
        else:
            print("⚠️ All fields are required!")

    def view_students(self):
        """View all student records."""
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                records = list(reader)

                if not records:
                    print("\n📂 No student records found.")
                    return

                print("\n🎓 Student Records:")
                print(f"{'Name':<20}{'Age':<10}{'Grade':<10}")
                print("-" * 40)
                for row in records:
                    print(f"{row[0]:<20}{row[1]:<10}{row[2]:<10}")
        except FileNotFoundError:
            print("\n⚠️ No student data found. Add a record first!")

    def search_student(self):
        """Search for a student by name."""
        name = input("Enter student name to search: ").strip()
        found = False

        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                for row in reader:
                    if row and row[0].lower() == name.lower():
                        print(f"\n✅ Found: Name: {row[0]}, Age: {row[1]}, Grade: {row[2]}")
                        found = True
                        break

            if not found:
                print(f"\n❌ No record found for student '{name}'.")
        except FileNotFoundError:
            print("\n⚠️ No student data file found.")

    def main(self):
        """Main menu loop."""
        while True:
            print("\n=== Student Management System ===")
            print("1. View All Students")
            print("2. Add Student")
            print("3. Search Student")
            print("4. Exit")

            choice = input("Choose an option (1-4): ")

            if choice == "1":
                self.view_students()
            elif choice == "2":
                self.add_student()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                print("💾 Exiting... Goodbye!")
                break
            else:
                print("⚠️ Invalid choice. Please try again.")


if __name__ == "__main__":
    manager = StudentManager()
    manager.main()
