from bank.banking_system import BankingSystem

bank = BankingSystem()

while True:

    print("\n===== BANKING SYSTEM =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Transaction History")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        bank.create_account()

    elif choice == "2":
        bank.deposit()

    elif choice == "3":
        bank.withdraw()

    elif choice == "4":
        bank.check_balance()

    elif choice == "5":
        bank.transaction_history()

    elif choice == "6":
        print("Thank you")
        break

    else:
        print("Invalid choice")