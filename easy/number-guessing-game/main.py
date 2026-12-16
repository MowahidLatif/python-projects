import random

print('Welcome to the number guessing game!')
randomnum = random.randint(1, 10)
print('randomnum = ', randomnum)

while True:
    guess = int(input('Guess the number, its between 1 - 10 '))

    if guess == randomnum:
        print('You got it!')
        break

    elif guess > randomnum:
        print('Your guess is greater than the actual number')
    else:
        print('Your guess is less than the actual number')