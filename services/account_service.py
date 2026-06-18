import json
import os

from bank.account import Account

DATA_FILE = "data/accounts.json"


class AccountService:

    def __init__(self):
        self.accounts = self.load_accounts()

    def load_accounts(self):
        if not os.path.exists(DATA_FILE):
            return {}

        with open(DATA_FILE, "r") as file:
            data = json.load(file)

        accounts = {}

        for acc in data:
            account = Account(
                acc["account_no"],
                acc["customer_name"],
                acc["balance"]
            )
            accounts[account.account_no] = account

        return accounts

    def save_accounts(self):
        data = [acc.to_dict() for acc in self.accounts.values()]

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)

    def create_account(self, account_no, customer_name):
        if account_no in self.accounts:
            return False

        self.accounts[account_no] = Account(
            account_no,
            customer_name
        )

        self.save_accounts()
        return True

    def get_account(self, account_no):
        return self.accounts.get(account_no)