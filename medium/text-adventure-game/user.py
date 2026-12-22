def move_user(action, world, state):
    current_room = state['current_room']
    room = world[current_room]
    exits = room['exits']

    if current_room not in exits:
        print('We cannot go in here... the room does not exist here. ')

    locked_exits = room.get('locked_exits', {})

    if action in locked_exits and (current_room, action) not in state['unlocked_exits']:
        print('You do not have the keys for this room...')
        return

    state['current_room'] = exits[action]
    print(f"You move {action} to {world[state['current_room']]['name']}.")
    


