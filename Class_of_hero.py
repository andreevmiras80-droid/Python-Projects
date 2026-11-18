class Hero:
    def __init__(self, name: str, hp: int = 100):
        self.name = name
        self.hp = hp

    def take_damage(self, damage: int):
        self.hp -= damage
        if self.hp <= 0:
            self.hp = 0
            print(f"{self.name} получил смертельный урон и погиб!")
        else:
            print(f"{self.name} получил урон! Осталось здоровья: {self.hp}")

    def is_alive(self) -> bool:
        return self.hp > 0


my_hero = Hero("Артур", 50)
my_hero.take_damage(50)
print(my_hero.is_alive())  # False