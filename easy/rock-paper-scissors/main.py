import random

print('Welcome to the rock paper scissor game!')
user_score = 0
bot_score = 0

game_options = {
    0: 'scissor',
    1: 'rock',
    2: 'paper',
}

def win_check():
    if user_score == 5:
        print('User wins the match!')
    elif bot_score == 5:
        print('Bot wins the match!')
    else:
        print(f'Score -> User: {user_score} | Bot: {bot_score}\n')

while user_score < 5 and bot_score < 5:
    user = input('Pick your value: rock, paper or scissor: ').strip().lower()
    
    if user not in game_options.values():
        print("Invalid choice. Please type rock, paper, or scissor.\n")
        continue

    bot = game_options[random.randint(0, 2)]

    if user == bot:
        print("It's a tie!")

    elif (user == 'rock' and bot == 'scissor') or \
         (user == 'paper' and bot == 'rock') or \
         (user == 'scissor' and bot == 'paper'):
        user_score += 1
        print('You win this round!')
        
    else:
        bot_score += 1
        print('Bot wins this round!')

    win_check()
