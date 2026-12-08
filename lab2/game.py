
from abc import ABC, abstractmethod


# 1. GameObject

class GameObject:

    def __init__(self, id: int, name: str, x: int, y: int):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self) -> int:
        return self._id

    def getName(self) -> str:
        return self._name

    def getX(self) -> int:
        return self._x

    def getY(self) -> int:
        return self._y


# 2. Unit

class Unit(GameObject):

    def __init__(self, id: int, name: str, x: int, y: int,
                 hp: float):
        super().__init__(id, name, x, y)
        self._hp = max(0.0, hp)

    def isAlive(self) -> bool:
        return self._hp > 0

    def getHp(self) -> float:
        return self._hp

    def receiveDamage(self, damage: float) -> None:
        self._hp = max(0.0, self._hp - max(0.0, damage))


# 3. Building

class Building(GameObject):

    def __init__(self, id: int, name: str, x: int, y: int,
                 built: bool):
        super().__init__(id, name, x, y)
        self._built = built

    def isBuilt(self) -> bool:
        return self._built


# 4. Attacker interface

class Attacker(ABC):

    @abstractmethod
    def attack(self, unit: Unit) -> None:
        pass


# 5. Moveable interface

class Moveable(ABC):

    @abstractmethod
    def move(self, x: int, y: int) -> None:
        pass


# 6. Archer

class Archer(Unit, Attacker, Moveable):

    def __init__(self, id: int, name: str, x: int, y: int,
                 hp: float, damage: float):
        super().__init__(id, name, x, y, hp)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        if self.isAlive():
            unit.receiveDamage(self._damage)

    def move(self, x: int, y: int) -> None:
        if self.isAlive():
            self._x = x
            self._y = y


# 7. Fort

class Fort(Building, Attacker):

    def __init__(self, id: int, name: str, x: int, y: int,
                 built: bool, damage: float):
        super().__init__(id, name, x, y, built)
        self._damage = damage

    def attack(self, unit: Unit) -> None:
        if self.isBuilt():
            unit.receiveDamage(self._damage)


# 8. MobileHouse

class MobileHouse(Building, Moveable):

    def __init__(self, id: int, name: str, x: int, y: int,
                 built: bool):
        super().__init__(id, name, x, y, built)

    def move(self, x: int, y: int) -> None:
        if self.isBuilt():
            self._x = x
            self._y = y


# 9. Testing

if __name__ == "__main__":

    archer = Archer(1, "Archer", 2, 3, 100.0, 25.0)
    enemy = Unit(2, "Enemy", 6, 7, 100.0)
    fort = Fort(3, "Fort", 4, 5, True, 50.0)
    house = MobileHouse(4, "Mobile House", 1, 1, True)

    # GameObject test

    print("--- GAME OBJECT TEST ---")
    print("ID:", archer.getId())
    print("Name:", archer.getName())
    print("X:", archer.getX())
    print("Y:", archer.getY())

    # Unit test

    print("\n--- UNIT TEST ---")
    print("Enemy HP:", enemy.getHp())
    print("Enemy alive:", enemy.isAlive())

    # Archer test

    print("\n--- ARCHER TEST ---")
    archer.attack(enemy)
    print("Enemy HP after archer attack:", enemy.getHp())

    archer.move(5, 8)
    print("Archer position:", archer.getX(), archer.getY())

    # Fort test

    print("\n--- FORT TEST ---")
    print("Fort built:", fort.isBuilt())

    fort.attack(enemy)
    print("Enemy HP after fort attack:", enemy.getHp())

    # MobileHouse test

    print("\n--- MOBILE HOUSE TEST ---")
    print("House built:", house.isBuilt())
    print("Initial position:", house.getX(), house.getY())

    house.move(9, 4)
    print("New position:", house.getX(), house.getY())

    # Final attack

    print("\n--- FINAL ATTACK ---")

    archer.attack(enemy)

    print("Enemy HP:", enemy.getHp())
    print("Enemy alive:", enemy.isAlive())

    print("\n--- END OF TEST ---")
