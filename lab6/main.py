
import logging

logger = logging.getLogger(__name__)


class BankAccount:

    def __init__(self, accountNumber: str, balance: float = 0.0):

        if balance < 0:
            raise ValueError("Initial balance cannot be negative")

        self._accountNumber = accountNumber
        self._balance = float(balance)

    def deposit(self, amount: float) -> None:

        if amount <= 0:
            raise ValueError("Deposit amount must be positive")

        self._balance += amount

        logger.info("Deposit: %s", amount)

    def withdraw(self, amount: float) -> None:

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")

        if amount > self._balance:
            raise ValueError("Insufficient funds")

        self._balance -= amount

        logger.info("Withdrawal: %s", amount)

    def getBalance(self) -> float:

        return self._balance


# Demonstration

if __name__ == "__main__":

    account = BankAccount("ACC001", 1000.0)

    print("=== BANK ACCOUNT ===")
    print("Initial balance:", account.getBalance())

    account.deposit(500.0)
    print("Balance after deposit:", account.getBalance())

    account.withdraw(300.0)
    print("Balance after withdrawal:", account.getBalance())

    try:
        account.withdraw(2000.0)

    except ValueError as error:
        print("Error:", error)

    print("Final balance:", account.getBalance())
