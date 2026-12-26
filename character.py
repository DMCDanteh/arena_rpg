class Character:
    def __init__(self, name: str, char_class: str, health: int, strength: int, agility: int) -> None:
        self.name = name
        self.health = health
        self.max_health = health
        self.strength = strength
        self.agility = agility
        self.level = 1
        self.readiness = 0
        self.char_class = char_class
        self.defending = False

    def attack(self, target):
        if target.defending:
            damage = self.strength // 2
        else:
            damage = self.strength
        target.health -= damage
        print(f"{self.name} attacks {target.name} for {damage} damage!")
        target.health = max(target.health, 0)
        print(f"{target.name}'s remaining health is {target.health}.")
        if not target.is_alive():
            print(f"{target.name} perished!")

    def is_alive(self):
        return self.health > 0

    def gain_readiness(self):
        self.readiness += self.agility

    def is_ready(self):
        return self.readiness >= 100

    def spend_readiness(self):
        self.readiness -= 100

    def readiness_bar(self):
        filled_segments = min(self.readiness // 5, 20)
        empty_segments = 20 - filled_segments
        return ("█"*filled_segments)+("░"*empty_segments)
