import time


def combat(player, enemy):
    print(f"{player.name} encounters {enemy.name} get ready for battle!")
    if player.agility >= enemy.agility:
        first_attacker = player
        second_attacker = enemy
    else:
        first_attacker = enemy
        second_attacker = player
    display_readiness(player, enemy)
    print("\033[8;1H", end="", flush=True)
    while first_attacker.is_alive() and second_attacker.is_alive():
        time.sleep(0.5)
        first_attacker.gain_readiness()
        second_attacker.gain_readiness()
        display_readiness(player, enemy)
        while first_attacker.is_ready() and second_attacker.is_alive():
            action = execute_turn(first_attacker, second_attacker, player, enemy)
            if action == "flee":
                return action
        while second_attacker.is_alive() and second_attacker.is_ready() and first_attacker.is_alive():
            action = execute_turn(second_attacker, first_attacker, player, enemy)
            if action == "flee":
                return action
    if not player.is_alive():
        print("You lose!")
    else:
        print("Victory!")

def execute_turn(attacker, target, player, enemy):
    if attacker is player:
        player.defending = False
        action = player_turn()
        if action == "flee":
            return action
        elif action == "attack":
            attacker.attack(target)
        elif action == "defend":
            player.defending = True
    else:
        attacker.attack(target)
    attacker.spend_readiness()
    display_readiness(player, enemy)

def display_readiness(player, enemy):
    print("\0337", end="")
    print("\033[5;1H\033[2K", end="")
    print(f"{player.name:<13}[{player.readiness_bar()}] {player.readiness}/100", end="")
    print("\033[6;1H\033[2K", end="")
    print(f"{enemy.name:<13}[{enemy.readiness_bar()}] {enemy.readiness}/100", end="")
    print("\0338", end="", flush=True)

def setup_display():
    print("\033[2J\033[H", end="")
    print("\033[8;r", end="")
    print("\033[1;1H", end="", flush=True)

def player_turn():
    while True:
        print("""1. Attack.
2. Use a skill or spell (Coming Soon).
3. Use an Item (Coming Soon).
4. Defend.
5. Flee.""")
        player_input = input("Select an option: ")
        if player_input == "1":
            return "attack"
        elif player_input == "2" or player_input == "3":
            print("Coming Soon...")
        elif player_input == "4":
            return "defend"
        elif player_input == "5":
            return "flee"
        else:
            print("Invalid button press.")
