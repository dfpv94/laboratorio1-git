
from abc import ABC, abstractmethod


# ==========================================
# 1. STRATEGY
# ==========================================

class AttackStrategy(ABC):

    @abstractmethod
    def attack(self):
        pass


class SwordAttack(AttackStrategy):

    def attack(self):
        return "Attacking with a sword"


class BowAttack(AttackStrategy):

    def attack(self):
        return "Attacking with a bow"


class MagicAttack(AttackStrategy):

    def attack(self):
        return "Attacking with magic"


class Warrior:

    def __init__(self, name, strategy: AttackStrategy):
        self.name = name
        self._strategy = strategy

    def setStrategy(self, strategy: AttackStrategy):
        self._strategy = strategy

    def attack(self):
        return f"{self.name}: {self._strategy.attack()}"


# ==========================================
# 2. CHAIN OF RESPONSIBILITY
# ==========================================

class DamageHandler(ABC):

    def __init__(self):
        self._next_handler = None

    def setNext(self, handler):
        self._next_handler = handler
        return handler

    def handle(self, damage):

        if self._next_handler is not None:
            return self._next_handler.handle(damage)

        return damage


class ShieldHandler(DamageHandler):

    def handle(self, damage):
        damage = max(0, damage - 20)
        print(f"Damage after shield: {damage}")
        return super().handle(damage)


class ArmorHandler(DamageHandler):

    def handle(self, damage):
        damage = max(0, damage - 15)
        print(f"Damage after armor: {damage}")
        return super().handle(damage)


class MagicProtectionHandler(DamageHandler):

    def handle(self, damage):
        damage = max(0, damage - 10)
        print(f"Damage after magic protection: {damage}")
        return super().handle(damage)


class HealthHandler(DamageHandler):

    def __init__(self, health):
        super().__init__()
        self.health = health

    def handle(self, damage):
        self.health = max(0, self.health - damage)
        print(f"Remaining health: {self.health}")
        return self.health


# ==========================================
# 3. ITERATOR
# ==========================================

class GameUnit:

    def __init__(self, name, health):
        self.name = name
        self.health = health

    def __str__(self):
        return f"{self.name}: {self.health} HP"


class ArmyIterator:

    def __init__(self, units):
        self._units = units
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):

        if self._index >= len(self._units):
            raise StopIteration

        unit = self._units[self._index]
        self._index += 1

        return unit


class Army:

    def __init__(self):
        self._units = []

    def addUnit(self, unit: GameUnit):
        self._units.append(unit)

    def __iter__(self):
        return ArmyIterator(self._units)


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    # Strategy test

    print("=== 1. STRATEGY ===")

    warrior = Warrior("Warrior", SwordAttack())

    print(warrior.attack())
    assert warrior.attack() == "Warrior: Attacking with a sword"

    warrior.setStrategy(BowAttack())

    print(warrior.attack())
    assert warrior.attack() == "Warrior: Attacking with a bow"

    warrior.setStrategy(MagicAttack())

    print(warrior.attack())
    assert warrior.attack() == "Warrior: Attacking with magic"


    # Chain of Responsibility test

    print("\n=== 2. CHAIN OF RESPONSIBILITY ===")

    shield = ShieldHandler()
    armor = ArmorHandler()
    magic = MagicProtectionHandler()
    health = HealthHandler(100)

    shield.setNext(armor).setNext(magic).setNext(health)

    initial_damage = 80

    print("Initial health:", health.health)
    print("Initial damage:", initial_damage)

    result = shield.handle(initial_damage)

    assert result == 65

    # Test damage smaller than shield protection

    print("\nSecond attack:")
    print("Initial damage: 10")

    result = shield.handle(10)

    assert result == 65


    # Iterator test

    print("\n=== 3. ITERATOR ===")

    army = Army()

    army.addUnit(GameUnit("Warrior", 150))
    army.addUnit(GameUnit("Archer", 100))
    army.addUnit(GameUnit("Mage", 80))
    army.addUnit(GameUnit("Knight", 200))

    for unit in army:
        print(unit)

    names = [unit.name for unit in army]

    assert names == ["Warrior", "Archer", "Mage", "Knight"]

    # Test independent iterators

    iterator1 = iter(army)
    iterator2 = iter(army)

    assert next(iterator1).name == "Warrior"
    assert next(iterator1).name == "Archer"
    assert next(iterator2).name == "Warrior"

    # Test empty collection

    assert list(Army()) == []

    print("\n=== ALL TESTS PASSED ===")

