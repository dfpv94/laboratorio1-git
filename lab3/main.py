
from abc import ABC, abstractmethod


# ==========================================
# 1. SINGLETON
# ==========================================

class GameSettings:

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.volume = 100
            cls._instance.difficulty = "Normal"

        return cls._instance


# ==========================================
# 2. FACTORY METHOD
# ==========================================

class Weapon(ABC):

    @abstractmethod
    def use(self):
        pass


class Sword(Weapon):

    def use(self):
        return "Attacking with a sword"


class Bow(Weapon):

    def use(self):
        return "Attacking with a bow"


class WeaponFactory(ABC):

    @abstractmethod
    def createWeapon(self) -> Weapon:
        pass

    def attack(self):
        weapon = self.createWeapon()
        return weapon.use()


class SwordFactory(WeaponFactory):

    def createWeapon(self) -> Weapon:
        return Sword()


class BowFactory(WeaponFactory):

    def createWeapon(self) -> Weapon:
        return Bow()


# ==========================================
# 3. ABSTRACT FACTORY
# ==========================================

class Soldier(ABC):

    @abstractmethod
    def fight(self):
        pass


class Transport(ABC):

    @abstractmethod
    def move(self):
        pass


class MedievalSoldier(Soldier):

    def fight(self):
        return "Medieval soldier fights with a sword"


class ModernSoldier(Soldier):

    def fight(self):
        return "Modern soldier fights with a rifle"


class Horse(Transport):

    def move(self):
        return "Horse is moving"


class Tank(Transport):

    def move(self):
        return "Tank is moving"


class ArmyFactory(ABC):

    @abstractmethod
    def createSoldier(self) -> Soldier:
        pass

    @abstractmethod
    def createTransport(self) -> Transport:
        pass


class MedievalArmyFactory(ArmyFactory):

    def createSoldier(self) -> Soldier:
        return MedievalSoldier()

    def createTransport(self) -> Transport:
        return Horse()


class ModernArmyFactory(ArmyFactory):

    def createSoldier(self) -> Soldier:
        return ModernSoldier()

    def createTransport(self) -> Transport:
        return Tank()


# ==========================================
# 4. BUILDER
# ==========================================

class Character:

    def __init__(self):
        self.name = ""
        self.health = 0
        self.weapon = ""
        self.armor = ""

    def show(self):
        return (
            f"Name: {self.name}, "
            f"Health: {self.health}, "
            f"Weapon: {self.weapon}, "
            f"Armor: {self.armor}"
        )


class CharacterBuilder:

    def __init__(self):
        self._character = Character()

    def setName(self, name):
        self._character.name = name
        return self

    def setHealth(self, health):
        self._character.health = health
        return self

    def setWeapon(self, weapon):
        self._character.weapon = weapon
        return self

    def setArmor(self, armor):
        self._character.armor = armor
        return self

    def build(self):
        character = self._character
        self._character = Character()
        return character


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    # Singleton test

    print("=== 1. SINGLETON ===")

    settings1 = GameSettings()
    settings2 = GameSettings()

    settings1.volume = 75
    settings1.difficulty = "Hard"

    print("Same instance:", settings1 is settings2)
    print("Volume:", settings2.volume)
    print("Difficulty:", settings2.difficulty)

    assert settings1 is settings2
    assert settings2.volume == 75

    # Factory Method test

    print("\n=== 2. FACTORY METHOD ===")

    swordFactory = SwordFactory()
    bowFactory = BowFactory()

    print(swordFactory.attack())
    print(bowFactory.attack())

    assert isinstance(swordFactory.createWeapon(), Sword)
    assert isinstance(bowFactory.createWeapon(), Bow)

    # Abstract Factory test

    print("\n=== 3. ABSTRACT FACTORY ===")

    medievalFactory = MedievalArmyFactory()
    modernFactory = ModernArmyFactory()

    medievalSoldier = medievalFactory.createSoldier()
    medievalTransport = medievalFactory.createTransport()

    modernSoldier = modernFactory.createSoldier()
    modernTransport = modernFactory.createTransport()

    print("Medieval army:")
    print(medievalSoldier.fight())
    print(medievalTransport.move())

    print("\nModern army:")
    print(modernSoldier.fight())
    print(modernTransport.move())

    assert isinstance(medievalSoldier, MedievalSoldier)
    assert isinstance(medievalTransport, Horse)
    assert isinstance(modernSoldier, ModernSoldier)
    assert isinstance(modernTransport, Tank)

    # Builder test

    print("\n=== 4. BUILDER ===")

    builder = CharacterBuilder()

    warrior = (
        builder
        .setName("Warrior")
        .setHealth(150)
        .setWeapon("Sword")
        .setArmor("Heavy armor")
        .build()
    )

    archer = (
        builder
        .setName("Archer")
        .setHealth(100)
        .setWeapon("Bow")
        .setArmor("Light armor")
        .build()
    )

    print(warrior.show())
    print(archer.show())

    assert warrior is not archer
    assert warrior.name == "Warrior"
    assert archer.name == "Archer"
    assert warrior.health == 150
    assert archer.health == 100

    print("\n=== ALL TESTS PASSED ===")
