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
        else:
            print('You have no accounts, create one today! ')


    def create_account(self):
        self.account_id += 1
        name = str(input('Name of new account: '))
        balance = float(input('Balance of new account: '))
        new_account = Account(name, self.account_id, balance)
        self.accounts.append(new_account)
        print('New Account Created! ')

    def get_account(self, account_id):
        for account in self.accounts:
            if account.id == account_id:
                return account
        return None
