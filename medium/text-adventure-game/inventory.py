
def add_inventory(action, world, state):
    item = world[state['current_room']]['items']
    if action in item:
        item.remove(action)
        state['inventory'].append(action)
        print(f'Youve picked up said {action}')
    else:
        print(f'There is not {action} here... ')


def print_inventory(action, world, state):
    inventory = state['inventory']
    if inventory:
        for item in inventory:
            print(item)
    else:
        print('Inventory Empty')

def use_inventory(action, world, state):

    if action not in state['inventory']:
        print(f"You don't have a {action}.")
        return
    
    current_room = state["current_room"]
    locked_exits = world[current_room].get("locked_exits", {})

    for direction, item in locked_exits.items():
        if item == action:
            door_key = (current_room, direction)
            if door_key in state['unlocked_exits']:
                print('This door is already unlocked... ')
            else:
                state['unlocked_exits'].add(door_key)
            return

    print('You cannot use the {action} here')
