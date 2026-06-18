import json
import os

from bank.transaction import Transaction

DATA_FILE = "data/transactions.json"


class TransactionService:

    def save_transaction(self, transaction):

        transactions = []

        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as file:
                try:
                    transactions = json.load(file)
                except:
                    transactions = []

        transactions.append(transaction.to_dict())

        with open(DATA_FILE, "w") as file:
            json.dump(transactions, file, indent=4)

    def get_transactions(self, account_no):

        if not os.path.exists(DATA_FILE):
            return []

        with open(DATA_FILE, "r") as file:
            transactions = json.load(file)

        return [
            t for t in transactions
            if t["account_no"] == account_no
        ]