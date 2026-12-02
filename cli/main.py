"""Входна точка на играта "Битка в подземието"."""
from hero import Hero
from monster import Monster

TOTAL_LEVELS = 4


def fight(hero, monster):
    """Една битка. Връща True, ако героят е победил."""
    print(f"\n=== Среща те {monster.name}! ===")
    while hero.is_alive() and monster.is_alive():
        print(f"\n{hero}\n{monster}")
        print("1) Удар   2) Огнена топка (15 мана)   3) Отвара (+40 HP)")
        choice = input("Избор: ").strip()

        if choice == "1":
            dmg = hero.attack(monster)
        elif choice == "2":
            dmg = hero.fireball(monster)
        elif choice == "3":
            hero.use_potion()
            dmg = 0
        else:
            print("  Невалиден избор, губиш хода си!")
            dmg = 0

        if dmg:
            print(f"  Нанасяш {dmg} щета на {monster.name}.")

        if monster.is_alive():
            dmg = monster.attack(hero)   # полиморфизъм в действие
            print(f"  {monster.name} те удря за {dmg}.")

    return hero.is_alive()


def main():
    print("⚔️  БИТКА В ПОДЗЕМИЕТО ⚔️")
    name = input("Как се казва героят ти? ").strip() or "Безименен"
    hero = Hero(name)

    for level in range(TOTAL_LEVELS):
        monster = Monster.create(level)
        if not fight(hero, monster):
            print(f"\n💀 {hero.name} падна в битка. Край на играта.")
            return
        print(f"\n✅ Победи {monster.name}!")
        hero.rest_after_fight()

    print(f"\n🏆 Браво, {hero.name}! Победи дракона и спаси подземието!")


if __name__ == "__main__":
    main()
