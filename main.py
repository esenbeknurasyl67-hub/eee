import random

hp = 100
gold = 0

print("=== RPG ИГРА ===")

while hp > 0:
    print("\nHP:", hp)
    print("Золото:", gold)

    action = input("Идти дальше? (да/нет): ")

    if action != "да":
        break

    event = random.randint(1, 3)

    if event == 1:
        enemy = random.randint(10, 30)
        print("На тебя напал монстр!")

        if random.randint(1, 100) > 40:
            print("Ты победил!")
            gold += enemy
        else:
            damage = random.randint(5, 20)
            hp -= damage
            print("Монстр ударил тебя на", damage)

    elif event == 2:
        treasure = random.randint(20, 50)
        gold += treasure
        print("Ты нашёл сундук!")
        print("+", treasure, "золота")

    else:
        heal = random.randint(5, 15)
        hp += heal
        print("Ты нашёл зелье")
        print("+", heal, "HP")

print("\nИгра окончена")
print("Золото:", gold)