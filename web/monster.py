"""Класът Monster - противниците."""
import random
from character import Character


class Monster(Character):
    """Чудовище. Всяка 3-та атака е яростна (двойна щета)."""

    def __init__(self, name, hp, attack_power, emoji):
        super().__init__(name, hp, attack_power, emoji)
        self.__turns = 0   # брояч на ходовете (капсулиран)

    # --- Полиморфизъм: друга реализация на attack() ---
    def attack(self, target):
        self.__turns += 1
        damage = random.randint(self.attack_power - 2, self.attack_power + 2)
        text = ""
        if self.__turns % 3 == 0:
            damage *= 2
            text = f"😡 {self.name} е в ярост! "
        target.take_damage(damage)
        return f"{text}{self.name} те удря за {damage}."

    @staticmethod
    def create(level):
        """Фабричен метод - създава чудовище според нивото."""
        monsters = [
            ("Гоблин", 40, 6, "👺"),
            ("Орк", 60, 9, "👹"),
            ("Тъмен рицар", 80, 12, "🗡️"),
            ("Дракон", 120, 16, "🐉"),
        ]
        name, hp, power, emoji = monsters[min(level, len(monsters) - 1)]
        return Monster(name, hp, power, emoji)
