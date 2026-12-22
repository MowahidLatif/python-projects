from account import Account

class Bank:

    def __init__(self, name):
        self.name = name
        self.accounts = []
        self.account_id = 0

    def view_accounts(self):
        if self.accounts:
            for account in self.accounts:
                print(f"{account.name} (ID: {account.id}) - ${account.balance:.2f}")


    def create_account(self):
        self.account_id += 1
        name = str(input('Name of new account: '))
        balance = float(input('Balance of new account: '))
        new_account = Account(name, self.account_id, balance)
        self.acconuts.append(new_account)
        print('New Account Created!')
