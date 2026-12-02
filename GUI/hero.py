"""Класът Hero - играчът."""
import random
from character import Character


class Hero(Character):
    """Герой, управляван от играча. Наследява Character."""

    FIREBALL_COST = 15

    def __init__(self, name):
        super().__init__(name, hp=100, attack_power=12, emoji="🧙")
        self.mana = 30
        self.potions = 3

    # --- Полиморфизъм: собствена реализация на attack() ---
    def attack(self, target):
        damage = random.randint(self.attack_power - 3, self.attack_power + 3)
        text = ""
        if random.random() < 0.2:          # 20% шанс за критичен удар
            damage *= 2
            text = "⚡ КРИТИЧЕН УДАР! "
        target.take_damage(damage)
        return f"{text}Нанасяш {damage} щета на {target.name}."

    def can_cast(self):
        return self.mana >= self.FIREBALL_COST

    def fireball(self, target):
        """Специална атака - струва 15 мана."""
        self.mana -= self.FIREBALL_COST
        damage = self.attack_power * 2 + random.randint(0, 8)
        target.take_damage(damage)
        return f"🔥 Огнена топка! {damage} щета на {target.name}."

    def use_potion(self):
        """Лекува 40 HP."""
        self.potions -= 1
        self.heal(40)
        return "🧪 Пиеш отвара и си връщаш 40 HP."

    def rest_after_fight(self):
        """След победа си връща малко мана и живот."""
        self.mana = min(30, self.mana + 10)
        self.heal(15)
