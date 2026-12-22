import user
import inventory

print('Welcome to the text adventure game')
print('Your goal, as of now, is to make it to your bedroom...')
print('You will start off by the main door of the home... good luck!')
print('------------------')
print('How to Play:')
print('You can move by saying "go north/south/east/west"')
print('You can pick up items by saying "take [name of item]"')
print('You can use items by saying "use [name of item]"')
print('------------------')

world = {
    "main_door": {
        "name": "Main door",
        "description": "You are standing by the main door. A hallway leads north.",
        "exits": {
            "north": "hallway",
        },
        "items": ["key"],
        "locked_exits": {},
    },
    "hallway": {
        "name": "Hall way",
        "description": "You are in the hallway. Main door is south; a locked bedroom door is north.",
        "exits": {
            "south": "main_door",
            "north": "bedroom",
        },
        "items": [],
        "locked_exits": {
            "north": "key",
        },
    },
    "bedroom": {
        "name": "Bed room",
        "description": "You made it into the bedroom. South leads back to the hallway.",
        "exits": {
            "south": "hallway",
        },
        "items": [],
        "locked_exits": {},
    },
}

state = {
    "current_room": "main_door",
    "inventory": [],
    "unlocked_exits": set(),
}

while True:
    print("Your location:",  state["current_room"])
    print("Description:", world[state["current_room"]]["description"])
    response = input("> ").split()
    verb, action = str(response[0]), str(response[1])

    match (verb):
        case 'go':
            user.move_user(action, world, state)

        case 'take':
            inventory.add_inventory(action, world, state)

        case 'use':
            inventory.use_inventory(action, world, state)

        case 'inventory':
            inventory.print_inventory(action, world, state)

        case "look":
            continue

        case "quit" | "exit":
            print("Goodbye!")
            break

        case _:
            print("That is not option... try again")

    print("---------------")

    if state['current_room'] == 'bedroom':
        print('You won! Game over!')
        break

