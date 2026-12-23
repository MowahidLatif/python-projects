from datetime import datetime
from transaction import Transaction

class Account:
    def __init__(self, name, account_id, balance):
        self.name = name
        self.id = account_id
        self.transactions = []
        self.balance = balance

    def view_balance(self):
        if self.balance is not None:
            print(f"The total balance is ${self.balance:.2f}")

    def withdraw_cash(self):

        amount = int(input('What amount would you like to depoist? '))

        if self.balance > 0:
            final = self.balance - amount
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            note = str(input('Would you like to add a note for your records? '))
            new_transaction = Transaction(
                transaction_type="withdraw",
                amount=amount,
                timestamp=timestamp,
                note=note,
                final_balance=self.balance
            )
            self.transactions.append(new_transaction)

            if final < 0:
                print('Your bank accnout is less an $0.00')
            else:
                print('Your new value is: ', self.balance)
        else:
            print('Insuffent funds, you cannot cash out negative value')

    def deposit_cash(self):
        amount = int(input('What amount would you like to depoist? '))

        if amount < 0:
            print('Deposit value must be greater than 0')
            return

        note = str(input('Would you like to add a note for your records? '))
        
        if self.balance > 0:
            new_amount = self.balance + amount
            self.balance = new_amount
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            new_transaction = Transaction(
                transaction_type="deposit",
                amount=amount,
                timestamp=timestamp,
                note=note,
                final_balance=self.balance
            )
            self.transactions.append(new_transaction)
            print(f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}")
            return

    def print_transaction(self):
        if self.transactions:
            for values in self.transactions:
                print(values)
        else:
            print("No transactions recorded.")
