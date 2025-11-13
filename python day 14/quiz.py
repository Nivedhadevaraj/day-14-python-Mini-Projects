import csv

def add_score():
    name = input("Enter student name: ").strip()
    subject = input("Enter subject: ").strip()
    score = input("Enter score: ").strip()

    if name and subject and score:
        with open("scores.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, subject, score])
        print(f" Score added for {name} in {subject}.")
    else:
        print(" All fields are required!")


def view_scores():
    try:
        with open("scores.csv", "r") as file:
            reader = csv.reader(file)
            records = list(reader)

            if not records:
                print("\n No quiz scores found.")
                return

            print("\n All Quiz Scores:")
            print(f"{'Student Name':<20}{'Subject':<15}{'Score'}")
            print("-" * 45)
            for row in records:
                print(f"{row[0]:<20}{row[1]:<15}{row[2]}")
    except FileNotFoundError:
        print("\n No data found. Add some quiz scores first!")


def search_score():
    name = input("Enter student name to search: ").strip()
    found = False

    try:
        with open("scores.csv", "r") as file:
            reader = csv.reader(file)
            print(f"\n Scores for {name}:")
            for row in reader:
                if row and row[0].lower() == name.lower():
                    print(f"Subject: {row[1]} | Score: {row[2]}")
                    found = True

            if not found:
                print(f" No records found for '{name}'.")
    except FileNotFoundError:
        print("\n No score file found. Add records first!")


def main():
    while True:
        print("\n=== Quiz Score Manager ===")
        print("1. Add Quiz Score")
        print("2. View All Scores")
        print("3. Search by Student Name")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_score()
        elif choice == "2":
            view_scores()
        elif choice == "3":
            search_score()
        elif choice == "4":
            print("💾 Exiting... Goodbye!")
            break
        else:
            print(" Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
