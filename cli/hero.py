"""Класът Hero - играчът."""
import random
from character import Character


class Hero(Character):
    """Герой, управляван от играча. Наследява Character."""

    def __init__(self, name):
        super().__init__(name, hp=100, attack_power=12)
        self.mana = 30
        self.potions = 3

    # --- Полиморфизъм: собствена реализация на attack() ---
    def attack(self, target):
        damage = random.randint(self.attack_power - 3, self.attack_power + 3)
        # 20% шанс за критичен удар
        if random.random() < 0.2:
            damage *= 2
            print("  ⚡ КРИТИЧЕН УДАР!")
        target.take_damage(damage)
        return damage

    def fireball(self, target):
        """Специална атака - струва 15 мана."""
        if self.mana < 15:
            print("  Нямаш достатъчно мана!")
            return 0
        self.mana -= 15
        damage = self.attack_power * 2 + random.randint(0, 8)
        target.take_damage(damage)
        return damage

    def use_potion(self):
        """Лекува 40 HP, ако има отвара."""
        if self.potions == 0:
            print("  Нямаш повече отвари!")
            return False
        self.potions -= 1
        self.heal(40)
        return True

    def rest_after_fight(self):
        """След победа си връща малко мана и живот."""
        self.mana = min(30, self.mana + 10)
        self.heal(15)

    def __str__(self):
        return f"{super().__str__()} [Мана: {self.mana}] [Отвари: {self.potions}]"
