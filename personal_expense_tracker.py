
expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        item = input("Enter expense name: ")
        amount = float(input("Enter amount: "))

        expenses.append([item, amount])
        print("Expense added!")

    elif choice == "2":
        for expense in expenses:
            print(expense[0], "-", expense[1])

    elif choice == "3":
        total = 0
        for expense in expenses:
            total += expense[1]

        print("Total Expenses:", total)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")
      
