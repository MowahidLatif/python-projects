import random
import string

print('Welcome to your custom password generator')

password_length = int(input('What length should the password have: '))

user_choice = input('Should there be any symbols? (yes/no): ').strip().lower()
has_symbols = user_choice in ('yes', 'y', 'true')

if has_symbols:
    letters = string.ascii_lowercase + string.punctuation
else:
    letters = string.ascii_lowercase

password = ''.join(random.choices(letters, k = password_length))

print('---------------')
print(password)