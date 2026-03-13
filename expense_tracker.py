expenses = []

while True:
    print("\nExpense Tracker")
    print("1. Add Expense")
    print("2. View Total")
    print("3. Quit")

    choice = input("Choose an option: ")

    if choice == "1":
        amount = float(input("Enter expense amount: "))
        expenses.append(amount)
        print("Expense added!")

    elif choice == "2":
        total = sum(expenses)
        print("Total spending:", total)

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
