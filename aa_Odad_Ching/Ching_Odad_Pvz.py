class plant:

    def __init__(self, name, health, damage):
        self.name = name
        self.health = health
        self.damage = damage

    def attack(self, zombie):
        zombie.take_damage(self.damage)

    def take_damage(self, amount):
        self.health -= amount   


class zombie:

    def __init__(self, name, health, damage, distance):
        self.name = name
        self.health = health
        self.damage = damage
        self.distance = distance

    def attack(self, plant):
        plant.take_damage(self.damage)

    def move(self):
        if self. distance > 0:
            self.distance -= 1

    def take_damage(self, amount):
        self.health -= amount
        if self.health <= 0:
            print("zombie has died")

turn = 1

plant1 = plant("Peashooter", 100, 5)
plant2 = plant("Snowpea", 100, 5)
zombie1 = zombie("Wiggly", 100, 20, 3)

print(f"------Peashooter stats------")
print(f"Health: {plant1.health}")
print(f"Damage: {plant1.damage}")

print(f"------Snowpea stats------")
print(f"Health: {plant2.health}")
print(f"Damage: {plant2.damage}")

print(f"------Zombie stats------")
print(f"Health: {zombie1.health}")
print(f"Damage: {zombie1.damage}")
print(f"Distance: {zombie1.distance}")

while True:

    print(f"-------TURN: {turn}-------")
    if plant1.health > 0:
        plant1.attack(zombie1)
        print(f"Peashooter health: {plant1.health}")
        print(f"Wiggly health: {zombie1.health}")

    if plant2.health > 0:
        plant2.attack(zombie1)
        print(f"Snowpea health: {plant2.health}")
        print(f"Wiggly health: {zombie1.health}")

    if zombie1.health <= 0:
        print("-------!!! Plants have won !!!-------")
        break

    if zombie1.health > 0:
        zombie1.move()
        print(f"distance from plant: {zombie1.distance}")
    if zombie1.distance == 0:
        zombie1.attack(plant1)
        if plant1.health <= 0:
            zombie1.attack(plant2)

    if plant2.health <= 0 and plant1.health <= 0:
        print("-------!!! Zombie has won !!!-------")
        break


    turn += 1
