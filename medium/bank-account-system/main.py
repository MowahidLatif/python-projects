import account
import bank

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


while True:
    print('Options: ')
    print('1) View current balance')
    print('2) Deposit money')
    print('3) Withdraw money')
    # 4) Transfer money to another account.
    # 5) View transaction history.
    # 6) Sign out 

    action = int(input('What action would you like to take? '))

    match(action):
        case 1:
            account.view_balance()

login()