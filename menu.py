from character import Character
from combat import combat, setup_display

CLASS_STATS = {
    "Barbarian": {
        "health": 200,
        "strength": 40,
        "agility": 10,
    },
    "Rogue": {
        "health": 200,
        "strength": 20,
        "agility": 20,
    },
}

def main_menu():
    while True:
        print("1. Start Game")
        print("2. Load Game (Coming Soon)")
        print("3. Quit")
        user_input = input("Select an option: ")
        if user_input == "3":
            break
        elif user_input == "1":
            print("Starting game...")
            player = create_character()
            town_menu(player)
        elif user_input == "2":
            print("Coming Soon.")
        else:
            print("Invalid button press.")

def create_character():
    player_class = None
    player_name = None
    while True:
        print("1. Choose a Class.")
        print("2. Name your character.")
        print("3. Confirm and begin your adventure.")
        user_input = input("Select an option: ")
        if user_input == "1":
            while True:
                print("1. Barbarian. A warrior that hits hard but slow.")
                print("2. Rogue. A fighter that hits often for moderate damage.")
                class_input = input("Select an option: ")
                if class_input == "1":
                    print("You picked Barbarian.")
                    player_class = "Barbarian"
                    break
                elif class_input == "2":
                    print("You picked Rogue.")
                    player_class = "Rogue"
                    break
                else:
                    print("Invalid button press.")
        elif user_input == "2":
            while True:
                player_name = input("Write your name: ").strip()
                if player_name == "":
                    print("Please try again, your name can not be empty")
                else:
                    print(f"Your name is {player_name}")
                    break
        elif user_input == "3":
            if not player_class or not player_name:
                print("Please finish choosing a class and naming your character.")
            else:
                while True:
                    print(f"""Character Summary

Name: {player_name}
Class: {player_class}

1. Confirm and begin your adventure.
2. Return to character creation.""")
                    confirmation_input = input("Select an option: ")
                    if confirmation_input == "1":
                        stats = CLASS_STATS[player_class]
                        player_character = Character(player_name, player_class, **stats)
                        print("Starting adventure...")
                        return player_character
                    elif confirmation_input == "2":
                        break
                    else:
                        print("Invalid button press.")
        else:
            print("Invalid button press.")

def town_menu(player):
    while True:
        print(f"""Welcome to town, {player.name}


1. Arena
2. Character Stats
3. Skills (Coming Soon)
4. Inventory (Coming Soon)
5. Equipment (Coming Soon)
6. Shop (Coming Soon)
7. Rest (Coming Soon)
8. Save Game (Coming Soon)
9. Return to Main Menu""")
        town_input = input("Select an option: ")
        if town_input == "1":
            print("Entering Arena...")
            arena_menu(player)
        elif town_input == "2":
            print(f"""Character Stats:

Name: {player.name}
Level: {player.level}
Class: {player.char_class}
Health: {player.health}
Strength: {player.strength}
Agility: {player.agility}""")
        elif town_input in (str(i) for i in range(3, 9)):
            print("Coming Soon...")
        elif town_input == "9":
            print("Returning to Main Menu...")
            break
        else:
            print("Invalid button press.")

def arena_menu(player):
    while True:
        print(f"""Welcome to the Arena, {player.name}.
Select an arena (More coming soon):

1. Goblin Arena
2. Return to Town""")
        arena_input = input("Select an option: ")
        if arena_input == "1":
            print("Entering Goblin Arena.")
            goblin_arena(player)
        elif arena_input == "2":
            print("Returning to Town.")
            break
        else:
            print("Invalid button press.")

def goblin_arena(player):
    try:
        for fight in range(1, 4):
            player.readiness = 0
            goblin = Character("Little Shit", "Goblin", 60, 15, 10)
            setup_display()
            print(f"Starting fight {fight}/3.")
            combat(player, goblin)
            if not player.is_alive():
                print("Returning to arena menu.")
                break
        player.health = player.max_health
    finally:
        print("\0337\033[r\0338", end="", flush=True)
