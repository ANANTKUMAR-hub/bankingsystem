from datetime import datetime

class Transaction:
    def __init__(self, account_no, transaction_type, amount):
        self.account_no = account_no
        self.transaction_type = transaction_type
        self.amount = amount
        self.date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "account_no": self.account_no,
            "transaction_type": self.transaction_type,
            "amount": self.amount,
            "date": self.date
        }