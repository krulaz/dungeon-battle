from abc import ABC, abstractmethod


class Character(ABC):  # Базов (абстрактен) клас за всички герои в играта.
    def __init__(self, name, hp, attack_power):
        self.name = name
        self.attack_power = attack_power
        self.__hp = hp
        self.__max_hp = hp

    @property
    def hp(self):
        return self.__hp

    @property
    def max_hp(self):
        return self.__max_hp

    def is_alive(self):
        return self.__hp > 0

    def take_damage(self, amount):  # Намалява здравето, но не под 0.
        self.__hp = max(0, self.__hp - amount)

    def heal(self, amount):  # Лекува, но не над максимума.
        self.__hp = min(self.__max_hp, self.__hp + amount)

    @abstractmethod
    def attack(self, target):  # Абстрактен метод: всеки наследник реализира свойя атака
        pass

    def __str__(self):
        return f"{self.name} [HP: {self.hp}/{self.max_hp}]"

