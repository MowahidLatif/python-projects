import random
import string

print('Welcome to your custom password generator')

def main():
    length = get_password_length()
    symbols = has_symbols()
    password = generate_password(length, symbols)
    print(password)

def get_password_length():
    password_length = int(input('What length should the password have: '))
    return password_length


def has_symbols():
    user_choice = input('Should there be any symbols? (yes/no): ').strip().lower()
    has_symbols = user_choice in ('yes', 'y', 'true')
    return has_symbols

def generate_password(length, has_symbols):
    if has_symbols:
        letters = string.ascii_lowercase + string.punctuation
    else:
        letters = string.ascii_lowercase

    password = ''.join(random.choices(letters, k = length))

    return password

main()