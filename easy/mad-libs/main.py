import random



print('hello, welcome to mad libs')
noun = input('Enter a noun: ')
verb = input('Enter a verb: ')
adjective = input('Enter a adjective: ')

storybank = {
    1: f'Today I woke up feeling very {adjective}, so I decided to {verb} all the way to work. Along the way, I tripped over a giant {noun} sitting right in the middle of the sidewalk.',
    2: f"When I opened the fridge, I found a {adjective} {noun} staring back at me. Without thinking, I grabbed a spoon and started to {verb} as fast as I could.",
    3: f"Captain Miller looked out the spaceship window and spotted a {adjective} {noun} floating near Mars. She immediately ordered the crew to {verb} before it got too close."
}

randomnum = random.randint(1, 3)

print(storybank[randomnum])



