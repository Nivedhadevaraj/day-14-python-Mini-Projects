def add_expense():
    category = input("Enter category (e.g. Food, Travel): ")
    amount = input("Enter amount: ")
    date = input("Enter date (DD-MM-YYYY): ")

    with open("expenses.txt", "a") as file:  
        file.write(f"{category},{amount},{date}\n")

    print(f"✅ Expense added: {category} - ₹{amount} on {date}")


def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

            if not lines:
                print("\n📂 No expenses found.")
                return

            print("\n💰 All Expenses:")
            print(f"{'Category':<15}{'Amount':<10}{'Date'}")
            print("-" * 35)
            for line in lines:
                category, amount, date = line.strip().split(",")
                print(f"{category:<15}{amount:<10}{date}")
    except FileNotFoundError:
        print("\n⚠️ No expense file found. Add an expense first!")


def total_expenditure():
    """Calculate and display total expenditure."""
    total = 0
    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                parts = line.strip().split(",")
                if len(parts) >= 2:
                    total += float(parts[1])
        print(f"\n💵 Total Expenditure: ₹{total:.2f}")
    except FileNotFoundError:
        print("\n⚠️ No expenses recorded yet.")


def main():
    """Main menu loop."""
    while True:
        print("\n=== Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Total Expenditure")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            total_expenditure()
        elif choice == "4":
            print("💾 Goodbye! Expenses saved in 'expenses.txt'")
            break
        else:
            print("⚠️ Invalid choice, please try again.")


if __name__ == "__main__":
    main()
