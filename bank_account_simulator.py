
balance = 1000

while True:
    print("\n===== BANK ACCOUNT =====")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Your Balance:", balance)

    elif choice == "2":
        amount = float(input("Enter deposit amount: "))

        if amount > 0:
            balance += amount
            print("Money deposited successfully!")
        else:
            print("Invalid amount!")

    elif choice == "3":
        amount = float(input("Enter withdrawal amount: "))

        if amount <= 0:
            print("Invalid amount!")
        elif amount <= balance:
            balance -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance!")

    elif choice == "4":
        print("Thank you for banking!")
        break

    else:
        print("Invalid choice!")
      
