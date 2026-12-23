from character import Character


def combat(player, enemy):
    print(f"{player.name} encounters {enemy.name} get ready for battle!")
    if player.agility >= enemy.agility:
        first_attacker = player
        second_attacker = enemy
    else:
        first_attacker = enemy
        second_attacker = player
    while first_attacker.is_alive() and second_attacker.is_alive():
        first_attacker.gain_readiness()
        second_attacker.gain_readiness()
        while first_attacker.is_ready() and second_attacker.is_alive():
            first_attacker.attack(second_attacker)
            first_attacker.spend_readiness()
        while second_attacker.is_alive() and second_attacker.is_ready() and first_attacker.is_alive():
            second_attacker.attack(first_attacker)
            second_attacker.spend_readiness()
    if not player.is_alive():
        print("You lose!")
    else:
        print("Victory!")

def main():
    print("Welcome to Arena!")
    player = Character("Dante", 250, 50, 250)
    goblin = Character("Little Shit", 150, 10, 350)
    print(f"{player.name} enters the arena!")
    print(f"{goblin.name} enters the arena!")
    combat(player, goblin)

main()
