def move_user(action, world, state):
    curr_room = state['current_room']
    room = world[curr_room]
    exits = room['exits']

    if action not in exits:
        print('You cannot go that way... ')

    locked_exits = room.get("locked_exits", {})
    if action in locked_exits and (curr_room, action) not in state['unlocked_exist']:
        print('That was is locked, you need a key... ')

    state['current_room'] = exits[action]
    print(f"You move {action} to {world[state['current_room']]['name']}.")