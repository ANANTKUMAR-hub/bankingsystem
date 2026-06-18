from bank.transaction import Transaction
from services.account_service import AccountService
from services.transaction_service import TransactionService


class BankingSystem:

    def __init__(self):
        self.account_service = AccountService()
        self.transaction_service = TransactionService()

    def create_account(self):
        account_no = input("Account Number: ")
        name = input("Customer Name: ")

        if self.account_service.create_account(account_no, name):
            print("Account created successfully")
        else:
            print("Account already exists")

    def deposit(self):

        account_no = input("Account Number: ")
        amount = float(input("Amount: "))

        account = self.account_service.get_account(account_no)

        if account:
            account.deposit(amount)
            self.account_service.save_accounts()

            transaction = Transaction(
                account_no,
                "Deposit",
                amount
            )

            self.transaction_service.save_transaction(transaction)

            print("Deposit successful")
        else:
            print("Account not found")

    def withdraw(self):

        account_no = input("Account Number: ")
        amount = float(input("Amount: "))

        account = self.account_service.get_account(account_no)

        if account and account.withdraw(amount):

            self.account_service.save_accounts()

            transaction = Transaction(
                account_no,
                "Withdraw",
                amount
            )

            self.transaction_service.save_transaction(transaction)

            print("Withdrawal successful")

        else:
            print("Insufficient balance or account not found")

    def check_balance(self):

        account_no = input("Account Number: ")

        account = self.account_service.get_account(account_no)

        if account:
            print(f"Balance: ₹{account.balance}")
        else:
            print("Account not found")

    def transaction_history(self):

        account_no = input("Account Number: ")

        transactions = self.transaction_service.get_transactions(
            account_no
        )

        if not transactions:
            print("No transactions found")
            return

        for t in transactions:
            print(
                f"{t['date']} | "
                f"{t['transaction_type']} | "
                f"₹{t['amount']}"
            )