import account
from bank import Bank

print('Welcome to your personal bank account!')
username = 'Moe'
password = '123'

def login():
    while True:
        userguess = str(input('Enter username: '))
        passwordguess = str(input('Enter password: '))

        if userguess != username:
            print('Incorrect user name. Try again!')
            # break

        if password != passwordguess:
            print('Incorrect password. Try again!')
            # break

        if (userguess == username) and (password == passwordguess):
            print('Welcome to your bank account!')
            break


def accounts(selected_account):
    while True:
        print('Options: ')
        print('1) View current balance ')
        print('2) Deposit money ')
        print('3) Withdraw money ')
        print("4) Transfer money to another account. ")
        print("5) View transaction history. ")
        print("6) Go back to Accounts ")

        action = int(input('What action would you like to take? '))

        match(action):
            case 1:
                selected_account.view_balance()

            case 2:
                selected_account.deposit_cash()

            case 3:
                selected_account.withdraw_cash()

            case 4:
                pass

            case 5:
                selected_account.print_transaction()

            case 6:
                print('Going back to all accounts... ')
                break


def run_bank():
    my_bank = Bank("My Bank")

    print('Your current accounts are listed below: ')
    my_bank.view_accounts()

    while True:
            print('Options: ')
            print('1) Create an Account ')
            print('2) View All accounts ')
            print('3) Select an Account to edit ')
            action = int(input('What action would you like to take? '))


            match(action):
                case 1:
                    my_bank.create_account()

                case 2:
                    my_bank.view_accounts()

                case 3:
                    my_bank.view_accounts()
                    account_id = int(input('Which Account do you want to select: '))
                    selected_account = my_bank.get_account(account_id)

                    if selected_account:
                        accounts(selected_account)
                    else:
                       print('Account does not exist... ') 




login()
run_bank()
accounts()