"""Класът Game - държи състоянието на играта (трети "управляващ" клас)."""
from hero import Hero
from monster import Monster

TOTAL_LEVELS = 4


class Game:
    """Свързва героя и чудовищата и пази правилата на играта."""

    def __init__(self, hero_name):
        self.hero = Hero(hero_name)
        self.level = 0
        self.monster = Monster.create(self.level)
        self.state = "playing"          # playing / won / lost
        self.log = [f"Среща те {self.monster.name}!"]

    def play_turn(self, action):
        """Изпълнява един ход: първо героят, после чудовището."""
        if self.state != "playing":
            return
        hero, monster = self.hero, self.monster
        self.log = []

        # --- Ход на героя ---
        if action == "attack":
            self.log.append(hero.attack(monster))
        elif action == "fireball":
            if not hero.can_cast():
                self.log.append("Нямаш достатъчно мана!")
                return                      # не губи хода си
            self.log.append(hero.fireball(monster))
        elif action == "potion":
            if hero.potions == 0:
                self.log.append("Нямаш повече отвари!")
                return
            self.log.append(hero.use_potion())
        else:
            return

        # --- Чудовището умря? ---
        if not monster.is_alive():
            self.log.append(f"✅ Победи {monster.name}!")
            hero.rest_after_fight()
            self.level += 1
            if self.level >= TOTAL_LEVELS:
                self.state = "won"
            else:
                self.monster = Monster.create(self.level)
                self.log.append(f"Среща те {self.monster.name}!")
            return

        # --- Ход на чудовището (полиморфизъм: викаме просто attack) ---
        self.log.append(monster.attack(hero))
        if not hero.is_alive():
            self.state = "lost"
