print('Welcome to hangout!')

def main():
    mistakes = set()
    word = get_random_word()

    while True:
        guess = str(input("Guess a letter: "))

        if guess not in word:
            game_status_check(mistakes, guess)
            if len(mistakes) == 6:
                print('Game over, too many mistakes!')
                break

        else:
            for key in word.keys():
                if key == guess:
                    print('You got a letter: ', guess)
                    word[key] = True
                    print_word(word)
                    continue

        if game_win_check(word) == True:
            break

def get_random_word():
    mapp = {}
    word = str(input("Enter a random word... "))

    for char in word:
        mapp[char] = False

    # mapp_word(mapp)

    return mapp

def print_word(word):
    for key, val in word.items():
        if val == True:
            print(key)

def game_status_check(mistakes, guess):

    if guess in mistakes:
        print('Youve guessed this word before... ')
    else:
        mistakes.add(guess)
        print('Mistakes: ', mistakes)

def mapp_word(mapp):
    for key, val in mapp:
        print(f'${key} : ${val}')

def game_win_check(word):
    count = 0

    for val in word.values():
        if val == True:
            count += 1

    if count == len(word):
        print("You Win!")
        return True
    else:
        return False

main()
