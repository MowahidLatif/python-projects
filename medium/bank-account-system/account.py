class Account:
    def __init__(self, name, account_id, balance):
        self.name = name
        self.id = account_id
        self.transactions = []
        self.balance = balance

    def view_balance(self):
        if self.balance is not None:
            print(f"The total balance is ${self.balance:.2f}")

    def withdraw_cash(self, amount):
        if self.balance > 0:
            final = self.balance - amount
            if final < 0:
                print('Your bank accnout is less an $0.00')
            else:
                print('Your new value is: ', self.balance)
        else:
            print('Insuffent funds, you cannot cash out negative value')

    def deposit_cash(self, amount):
        if amount < 0:
            print('Deposit value must be greater than 0')
            return
        
        if self.balance > 0:
            new_amount = self.balance + amount
            self.balance = new_amount
            return

    def add_transaction(self, transaction):
        # state the transaction
        # append to the existing transaction record
        # append to the transaction class as well
        pass

    def print_transaction(self):
        pass