
from abc import ABC, abstractmethod


# ==========================================
# 1. PROXY
# ==========================================

class GameServer(ABC):

    @abstractmethod
    def connect(self, player):
        pass


class RealGameServer(GameServer):

    def connect(self, player):
        return f"{player} connected to the game server"


class GameServerProxy(GameServer):

    def __init__(self):
        self._server = RealGameServer()
        self._allowed_players = ["Warrior", "Archer", "Mage"]

    def connect(self, player):

        if player in self._allowed_players:
            return self._server.connect(player)

        return f"Access denied for {player}"


# ==========================================
# 2. BRIDGE
# ==========================================

class Weapon(ABC):

    @abstractmethod
    def use(self):
        pass


class Sword(Weapon):

    def use(self):
        return "sword"


class Bow(Weapon):

    def use(self):
        return "bow"


class MagicStaff(Weapon):

    def use(self):
        return "magic staff"


class Character(ABC):

    def __init__(self, weapon: Weapon):
        self._weapon = weapon

    def setWeapon(self, weapon: Weapon):
        self._weapon = weapon

    @abstractmethod
    def attack(self):
        pass


class Warrior(Character):

    def attack(self):
        return f"Warrior attacks with a {self._weapon.use()}"


class Archer(Character):

    def attack(self):
        return f"Archer attacks with a {self._weapon.use()}"


class Mage(Character):

    def attack(self):
        return f"Mage attacks with a {self._weapon.use()}"


# ==========================================
# 3. ADAPTER
# ==========================================

class GameUnit(ABC):

    @abstractmethod
    def attack(self):
        pass


class Soldier(GameUnit):

    def attack(self):
        return "Soldier attacks with a sword"


# Old class with an incompatible interface

class LegacyRobot:

    def fireLaser(self):
        return "Robot fires a laser"


# Adapter for the old class

class RobotAdapter(GameUnit):

    def __init__(self, robot: LegacyRobot):
        self._robot = robot

    def attack(self):
        return self._robot.fireLaser()


# ==========================================
# TESTING
# ==========================================

if __name__ == "__main__":

    # Proxy test

    print("=== 1. PROXY ===")

    server = GameServerProxy()

    print(server.connect("Warrior"))
    print(server.connect("Archer"))
    print(server.connect("UnknownPlayer"))

    assert server.connect("Warrior") == (
        "Warrior connected to the game server"
    )

    assert server.connect("UnknownPlayer") == (
        "Access denied for UnknownPlayer"
    )


    # Bridge test

    print("\n=== 2. BRIDGE ===")

    warrior = Warrior(Sword())
    archer = Archer(Bow())
    mage = Mage(MagicStaff())

    print(warrior.attack())
    print(archer.attack())
    print(mage.attack())

    assert warrior.attack() == "Warrior attacks with a sword"
    assert archer.attack() == "Archer attacks with a bow"
    assert mage.attack() == "Mage attacks with a magic staff"

    print("\nChanging weapons:")

    warrior.setWeapon(Bow())
    archer.setWeapon(MagicStaff())

    print(warrior.attack())
    print(archer.attack())

    assert warrior.attack() == "Warrior attacks with a bow"
    assert archer.attack() == "Archer attacks with a magic staff"


    # Adapter test

    print("\n=== 3. ADAPTER ===")

    soldier = Soldier()
    robot = LegacyRobot()

    adapted_robot = RobotAdapter(robot)

    units = [soldier, adapted_robot]

    for unit in units:
        print(unit.attack())

    assert soldier.attack() == "Soldier attacks with a sword"
    assert adapted_robot.attack() == "Robot fires a laser"

    assert isinstance(adapted_robot, GameUnit)

    print("\n=== ALL TESTS PASSED ===")

