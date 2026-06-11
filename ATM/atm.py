pin = "1234"
balance = 10000

entered_pin = input("Enter ATM PIN: ")

if entered_pin == pin:
    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == "1":
            print("Your balance is:", balance)

        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            print("Deposit successful.")
            print("Updated balance:", balance)

        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                print("Withdrawal successful.")
                print("Remaining balance:", balance)
            else:
                print("Insufficient balance.")

        elif choice == "4":
            print("Thank you for using ATM.")
            break

        else:
            print("Invalid choice. Please try again.")
else:
    print("Incorrect PIN.")
