from character import Character


def main():
    print("Welcome to Arena!")
    player = Character("Dante", 250, 50, 25)
    goblin = Character("Little Shit", 50, 10, 25)
    print(f"{player.name} enters the arena!")
    print(f"{goblin.name} enters the arena!")
    player.attack(goblin)

main()
