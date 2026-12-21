
def add_inventory(world, state):
    if world[state["current_room"]]["items"]:
        state['inventory'].append('key')
        world[state["current_room"]]["items"] = ""

def print_inventory(action, world, state):
    for item in state["inventory"]:
        print(item)

def use_inventory(action, world, state):
    if 'key' in state['inventory'] and world[state["current_room"]]["locked_exits"]:
        state["unlocked_exits"].add((world[state["current_room"]], action))

