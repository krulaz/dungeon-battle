"""Базов (абстрактен) клас за всички герои в играта."""
from abc import ABC, abstractmethod


class Character(ABC):
    """Общ родителски клас за Hero и Monster.

    Демонстрира:
      - абстракция (ABC + @abstractmethod)
      - капсулация (скрит атрибут __hp, достъп през property)
    """

    def __init__(self, name, hp, attack_power, emoji="🙂"):
        self.name = name
        self.attack_power = attack_power
        self.emoji = emoji
        self.__hp = hp          # двойно подчертаване = "частен" атрибут
        self.__max_hp = hp

    # --- Капсулация: четем здравето само през property ---
    @property
    def hp(self):
        return self.__hp

    @property
    def max_hp(self):
        return self.__max_hp

    @property
    def hp_percent(self):
        """Процент здраве - за лентата в уеб страницата."""
        return self.__hp * 100 // self.__max_hp

    def is_alive(self):
        return self.__hp > 0

    def take_damage(self, amount):
        """Намалява здравето, но не под 0."""
        self.__hp = max(0, self.__hp - amount)

    def heal(self, amount):
        """Лекува, но не над максимума."""
        self.__hp = min(self.__max_hp, self.__hp + amount)

    # --- Абстракция: всеки наследник МОРА да реализира attack() ---
    @abstractmethod
    def attack(self, target):
        """Атакува друг Character и връща текст за това какво се е случило."""
