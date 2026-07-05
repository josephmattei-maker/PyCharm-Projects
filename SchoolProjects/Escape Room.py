
"""
Room Types:
  * Treasure
    * Chest (Can give anything listed below)
    * Healing Item (Mushroom, Bread, Strange Pill)
    * Weapon (Stick, Sword, Rock, Bow)
    * Tool (Shovel, Map, Torch)
  * Exit
  * Key
  * Hazard
    * Goblin
    * Booby Trapped Hallway
    * Mimic Chest
  * Puzzle/Event
    * Select a Door (random hazard, random teleport, treasure)
    * Wishing Well
    * Gargoyle Riddle
    * Library
"""

import random

# CONSTANTS
MAX_WALLS = 4
MAX_TREASURE = 1
MAX_HAZARD = 1
MAX_PUZZLE = 2
SPAWN_TILES = ['t', 'p']

# Global Variables
player_hp = 5
strange_pill = False

# Rooms that repace walls during map generation
random_room  = ['t', 'h']

# Door Event
def door_event ():
    correct_door = random.randint(1, 3)
    print("Welcome to the Escape Room!")
    name = input('Whats your name: ')
    print(f'Welcome, {name}')
    guess = ''
    while guess != correct_door:
        guess = input('Pick a door: (1,2,3) ')
        if guess == str(correct_door):
            print('You escaped!')
            break
        print('Locked')

# Generate Rooms with Random room types
def room_gen():
    room_count = {'#': 0,'t': 0,'h': 0, 'k': 0, 'e': 0, 'p': 0} # Tracks how many rooms have spawned for each type
    room_chance = [50,17,17,16] # Chance of each room spawning
    room_types = ['#', 't', 'h', 'p'] # Reference for rooms
    room_set = ['#'] # Left wall
    while len(room_set) < 6: # Adds random room type
        n = random.choices(room_types, weights=room_chance, k=1)[0]
        room_set.append(n)

        room_count[n] += 1 # Tracks number of room types in a list.

        # Removes rooms if there are already enough
        if room_count['#'] > MAX_WALLS and '#' in room_types:
            idx = room_types.index('#')
            room_types.pop(idx)
            room_chance.pop(idx)
        if room_count['t'] > MAX_TREASURE and 't' in room_types:
            idx = room_types.index('t')
            room_types.pop(idx)
            room_chance.pop(idx)
        if room_count['h'] > MAX_HAZARD and 'h' in room_types:
            idx = room_types.index('h')
            room_types.pop(idx)
            room_chance.pop(idx)
        if room_count['p'] > MAX_PUZZLE and 'p' in room_types:
            idx = room_types.index('p')
            room_types.pop(idx)
            room_chance.pop(idx)
    room_set.append('#') # Right wall
    return room_set # Returns a list/row of room types

# Generates Map
def generate_map():

    game_map = [
        ['#', '#', '#', '#', '#', '#', '#'],
        room_gen(),
        room_gen(),
        room_gen(),
        room_gen(),
        room_gen(),
        ['#', '#', '#', '#', '#', '#', '#']
    ]

    # Overwrite random h or t tile with exit/key
    while True:
        rand_row = random.choice(game_map)
        idx = random.randint(1, 5)
        if rand_row[idx] in ['h', 't', 'p']:
            rand_row[idx] = 'e'
            break
    while True:
        rand_row = random.choice(game_map)
        if 'e' in rand_row: continue
        idx = random.randint(1, 5)
        if rand_row[idx] in ['h', 't', 'p']:
            rand_row[idx] = 'k'
            break

    # Overwrite walls on row 3 with h or t
    row_3 = game_map[3]
    for n in range(1, 6):
        if row_3[n] == '#': row_3[n] = random.choice(random_room)
    game_map[3] = row_3

    # Makes exit and key always accessible from top or bottom
    for row in range(1, 6):
        for col in range(1, 6):
            if game_map[row][col] == 'e':
                if game_map[row - 1][col] == '#': game_map[row - 1][col] = random.choice(random_room)
                if game_map[row + 1][col] == '#': game_map[row + 1][col] = random.choice(random_room)
            if game_map[row][col] == 'k':
                if game_map[row - 1][col] == '#': game_map[row - 1][col] = random.choice(random_room)
                if game_map[row + 1][col] == '#': game_map[row + 1][col] = random.choice(random_room)
    game_map[0] = ['#', '#', '#', '#', '#', '#', '#'] # Rewrites top and bottom rows to walls
    game_map[6] = ['#', '#', '#', '#', '#', '#', '#']

    # Additional map generation rule:
    # If tile has 4 surrounding walls, it turns into a wall
    for row in range(1, 6): # Iterate through rows
        for col in range(1, 6): # For every row, iterate through columns (checks EVERY tile)
            door_count = 0
            if row in [1, 3, 5]: continue
            if game_map[row][col] in ['#', 'k', 'e']: continue
            if game_map[row + 1][col] != '#': door_count += 1
            if game_map[row - 1][col] != '#': door_count += 1
            if game_map[row][col + 1] != '#': door_count += 1
            if game_map[row][col - 1] != '#': door_count += 1
            if door_count >= 4:
                game_map[row][col] = '#'

    return game_map

# Input Command Functions
def inventory_open(inv_items, game_map, player_row, player_col):
    global player_hp, strange_pill
    print('Inventory Opened')
    while True:
        count = 1
        print('Which item do you need? (Type \'exit\' to leave)')
        for item in inv_items:  # Create numbered list of inventory items
            print(str(count) + '. ' + item)
            count += 1
        item_choice = input(': ').lower()
        if item_choice == 'exit': break # Leave inventory

        if item_choice.isdigit():
            item_choice = inv_items[int(item_choice) - 1]

        if item_choice not in inv_items:
            print('You do not have that item.')
            continue

        elif item_choice == 'sword':
            # This item can only be used in SOME hazard rooms
            # Find a way to limit it using selection
            # Either in here or outside of this function
            pass
        elif item_choice == 'bread':
            print('What do you want to do with this bread?\n'
                  '1. Eat\n'
                  '2. None')
            item_usage = input(': ').lower()
            if item_usage in ['eat', '1']:
                print('You ate the bread and healed 2 HP')
                player_hp += 2
                continue
            elif item_usage in ['none', '2']:
                print('You put the bread back')
                continue
            else:
                print('That is not a command')
                continue
        elif item_choice == 'strange pill':
            print('What do you want to do with this strange pill?\n'
                  '1. Eat\n'
                  '2. None')
            item_usage = input(': ').lower()
            if item_usage in ['eat', '1']:
                print('You ate the strange pill and pass out\n'
                      'You wake up in a new room')
                strange_pill = True
                player_hp += 2
                break
            elif item_usage in ['none', '2']:
                print('You put the strange pill back')
                continue
            else:
                print('That is not a command')
                continue
        elif item_choice == 'rock':
            pass
        elif item_choice == 'map':
            print('You can access the map by leaving this menu and typing m')

# This function will be used to add or remove items
# (first parameter takes in inventory list,
# second will decide if the function adds or removes an item)
def inventory_edit(inv_items, alter):
    pass

# Lists commands
def get_help():
    print('List of commands:\n'
          '')

# Selects random treasure event
def treasure_room(inv_items):
    t_room_types = ['chest', 'sword', 'bread', 'strange pill', 'rock', 'map']
    # random_treasure = random.choice(t_room_types)
    random_treasure = 'chest'
    if random_treasure == 'chest':
        chest_contents = random.sample(t_room_types[1:6], 3)
        print('You see a chest!'
              '\nDo you want to open it?')
        open_chest = input(': ').lower()
        if open_chest in ['y', 'yes']:
            print('Inside the chest you find:')
            for item in chest_contents: print(item)
            print('Take everything?')
            take_everything = input(': ').lower()
            if take_everything in ['y', 'yes']:
                print('You take everything.')
                for item in chest_contents:
                    inv_items.append(item)
            if take_everything in ['n', 'no']: print('You leave the chest.')
        if open_chest in ['n', 'no']: print('You leave the chest.')
    if random_treasure == 'sword': pass
    if random_treasure == 'bread': pass
    if random_treasure == 'strange pill': pass
    if random_treasure == 'rock': pass
    if random_treasure == 'map': pass
    if random_treasure == 'torch': pass

# Selects random hazard event
def hazard_room(inv_items):
    global player_hp
    pass

# Selects random puzzle event
def puzzle_room():
    global player_hp
    pass

# Key Room Narration
def key_room(inv_items):
    if 'key' not in inv_items:
        print('STORY TEXT...')
        print('grab the key?')
        grab_key = input(': ').lower()
        if grab_key in ['y', 'yes']:
            inv_items.append('key')
            print('You grab the key'
                  '\nthere may be a locked door somewhere...')
        elif grab_key in ['n', 'no']: print('You move on...')
        else: print('invalid command, type yes or no')
    else:
        print('The room is empty'
              '\nYou already grabbed the key')

# States room was visited
# A room is only set to 'v' when it's been fully interacted with
def visited_room():
    pass

# States doors around player (NESW)
def state_surrounding_doors(doors):
    if len(doors) == 1:
        room_prompt = 'There is a door to the ' + doors[0]
    else:
        room_prompt = 'There is a door to the ' + ', '.join(doors[:-1]) + ', and ' + doors[-1]
    print(room_prompt)

def intro():
    print('\"Hello Traveller!\"'
          '\na little wizard shouts'
          '\n\"What is your name?\"')
    user_name = input(': ').lower()
    print(f'\"Hello {user_name}, welcome to my dungeon\"'
          f'\n\"Good luck!\"'
          f'\nThe wizard suddenly disappears...'
          f'\nType h for help, i for inventory, e to leave game, and n/e/s/w to move')

# Main Program
def main():

    # intro()

    inv_items = ['bread', 'strange pill', 'map']

    # Spawn Map
    game_map = generate_map()

    # Commands
    commands = {
        'north' : ['north', 'n'],
        'east' : ['east', 'e'],
        'south' : ['south', 's'],
        'west' : ['west', 'w'],
        'exit' : ['exit'],
        'inventory' : ['inventory', 'i', 'inv'],
        'help' : ['help', 'h'],
        'map' : ['map', 'm'],
        'location' : ['location', 'l'],
    }
    directions = commands['north'] + commands['east'] + commands['south'] + commands['west']

    #DOORS CHECK
    available_rooms = { 'north': False, 'east': False, 'south': False, 'west': False }

    # User Coordinates
    player_row, player_col = 0, 0

    doors = []

    # Counts how many doors are by player
    for direction in available_rooms:
        if available_rooms[direction]: doors.append(direction)
    while len(doors) == 0 or game_map[player_row][player_col] not in SPAWN_TILES:
        doors = []
        player_row = random.randint(1, 5)
        player_col = random.randint(1, 5)
        available_rooms['north'] = True if game_map[player_row - 1][player_col] != '#' else False
        available_rooms['east'] = True if game_map[player_row][player_col + 1] != '#' else False
        available_rooms['south'] = True if game_map[player_row + 1][player_col] != '#' else False
        available_rooms['west'] = True if game_map[player_row][player_col - 1] != '#' else False
        for direction in available_rooms:
            if available_rooms[direction]: doors.append(direction)

    # Repeating Game Loop
    while True:

        if inv_items.count('sword') > 1:
            print(inv_items.index('sword'))

        doors = []
        available_rooms['north'] = True if game_map[player_row - 1][player_col] != '#' else False
        available_rooms['east'] = True if game_map[player_row][player_col + 1] != '#' else False
        available_rooms['south'] = True if game_map[player_row + 1][player_col] != '#' else False
        available_rooms['west'] = True if game_map[player_row][player_col - 1] != '#' else False
        for direction in available_rooms:
            if available_rooms[direction]: doors.append(direction)
        state_surrounding_doors(doors)

        # Non-Direction Commands
        user_input = input(': ').lower()
        if user_input in commands['exit']: break # Exit Game
        elif user_input in commands['inventory']: inventory_open(inv_items, game_map, player_row, player_col) # Open Inventory
        elif user_input in commands['help']: get_help() # Ask for Help
        elif user_input in commands['location']: print([player_row]+[player_col])
        elif user_input in commands['map'] and 'map' in inv_items: # Opens map
            for row in game_map: print(' '.join(row))
        elif user_input in commands['map']:
            print('You do not have a map')

        # Direction Commands
        elif user_input in commands['north']: new_row, new_col = player_row - 1, player_col
        elif user_input in commands['east']: new_row, new_col = player_row, player_col + 1
        elif user_input in commands['south']: new_row, new_col = player_row + 1, player_col
        elif user_input in commands['west']: new_row, new_col = player_row, player_col - 1

        if strange_pill: # If player eats strange pill, reset spawn
            for direction in available_rooms:
                if available_rooms[direction]: doors.append(direction)

        # Runs checks based on user location
        if user_input in directions:

            # Wall Check

            if game_map[new_row][new_col] == '#':
                (print('Theres a wall'))
                continue
            else: (player_row, player_col) = new_row, new_col

            # Exit Check
            if game_map[new_row][new_col] == 'e':
                print('The room is entirely empty,'
                      '\nexcept a ladder leads to hatch in the ceiling')
                print('Climb ladder?')
                leave_room = input(': ').lower()
                while True:
                    if leave_room in ['yes', 'y']:
                        if 'key' not in inv_items:
                            print('The hatch is locked.')
                            break
                        if 'key' in inv_items:
                            print('The hatch is locked,'
                                  '\nYou insert your key and open the hatch.'
                                  '\nYou escaped!')
                            exit()
                    elif leave_room in ['no', 'n']:
                        print('You move on...')
                        break
                    else: print('Invalid command, type Yes or No')

            # Other Room Checks
            if game_map[player_row][player_col] == 't': treasure_room(inv_items)
            elif game_map[player_row][player_col] == 'h': hazard_room(inv_items)
            elif game_map[player_row][player_col] == 'p': puzzle_room()
            elif game_map[player_row][player_col] == 'k': key_room(inv_items)
            elif game_map[player_row][player_col] == 'v': visited_room()

        # Incorrect Input Handling
        found_type = False
        for cmd_type in commands.values():
            if user_input in cmd_type:
                found_type = True
                break
        if not found_type == True: print('Invalid command, Type h for help')

main()
