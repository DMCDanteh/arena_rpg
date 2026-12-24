from character import Character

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
            print(player.name, player.health, player.strength, player.agility)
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
                        player_character = Character(player_name, **stats)
                        print("Starting adventure...")
                        return player_character
                    elif confirmation_input == "2":
                        break
                    else:
                        print("Invalid button press.")
        else:
            print("Invalid button press.")

main_menu()
