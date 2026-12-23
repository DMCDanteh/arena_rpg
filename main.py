from character import Character


def combat(player, enemy):
    print(f"{player.name} encounters {enemy.name} get ready for battle!")
    while player.is_alive() and enemy.is_alive():
        player.attack(enemy)
        if enemy.is_alive():
            enemy.attack(player)
    if not player.is_alive():
        print("You lose!")
    else:
        print("Victory!")

def main():
    print("Welcome to Arena!")
    player = Character("Dante", 250, 50, 25)
    goblin = Character("Little Shit", 150, 10, 25)
    print(f"{player.name} enters the arena!")
    print(f"{goblin.name} enters the arena!")
    combat(player, goblin)

main()
