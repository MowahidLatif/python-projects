print('Welcome to the Caesar Cipher')

def main():
    user_input = get_user_input()
    multiplier = get_user_multiplier()
    cipher_code = cipher_user_code(user_input, multiplier)
    print(cipher_code)

def get_user_input():
    password = str(input('What is the word you want ciphered? ')).lower()
    return password

def get_user_multiplier():
    num = int(input('Enter the number you want ciphered upto? '))
    return num

def cipher_user_code(user_input, multipler):

    res = ""

    for char in user_input:
        val = (ord(char) - 97 + multipler) % 26  + 97
        res += chr(val)

    return res

main()