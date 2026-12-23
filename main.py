import time

from character import Character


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
            first_attacker.attack(second_attacker)
            first_attacker.spend_readiness()
            display_readiness(player, enemy)
        while second_attacker.is_alive() and second_attacker.is_ready() and first_attacker.is_alive():
            second_attacker.attack(first_attacker)
            second_attacker.spend_readiness()
            display_readiness(player, enemy)
    if not player.is_alive():
        print("You lose!")
    else:
        print("Victory!")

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

def main():
    setup_display()
    print("Welcome to Arena!")
    player = Character("Dante", 250, 50, 20)
    goblin = Character("Little Shit", 150, 10, 10)
    print(f"{player.name} enters the arena!")
    print(f"{goblin.name} enters the arena!")
    combat(player, goblin)

try:
    main()
finally:
    print("\0337\033[r\0338", end="", flush=True)
