class Account:
    def __init__(self, account_no, customer_name, balance=0):
        self.account_no = account_no
        self.customer_name = customer_name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return True
        return False

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

    def to_dict(self):
        return {
            "account_no": self.account_no,
            "customer_name": self.customer_name,
            "balance": self.balance
        }