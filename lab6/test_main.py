
import unittest
from unittest.mock import patch

from main import BankAccount


class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.account = BankAccount("ACC001", 1000.0)

    # 1. Default initial balance

    def test_default_balance(self):
        account = BankAccount("ACC002")
        self.assertEqual(account.getBalance(), 0.0)

    # 2. Valid initial balance

    def test_valid_initial_balance(self):
        self.assertEqual(self.account.getBalance(), 1000.0)

    # 3. Invalid initial balance

    def test_negative_initial_balance(self):

        with self.assertRaises(ValueError):
            BankAccount("ACC003", -100.0)

    # 4. Successful deposit

    def test_deposit(self):

        self.account.deposit(500.0)

        self.assertEqual(self.account.getBalance(), 1500.0)

    # 5. Invalid deposit amounts

    def test_invalid_deposit(self):

        for amount in [0.0, -100.0]:

            with self.subTest(amount=amount):

                with self.assertRaises(ValueError):
                    self.account.deposit(amount)

                self.assertEqual(
                    self.account.getBalance(), 1000.0
                )

    # 6. Successful withdrawal

    def test_withdraw(self):

        self.account.withdraw(300.0)

        self.assertEqual(self.account.getBalance(), 700.0)

    # 7. Withdraw the entire balance

    def test_withdraw_entire_balance(self):

        self.account.withdraw(1000.0)

        self.assertEqual(self.account.getBalance(), 0.0)

    # 8. Insufficient funds

    def test_insufficient_funds(self):

        with self.assertRaisesRegex(
            ValueError, "^Insufficient funds$"
        ):
            self.account.withdraw(2000.0)

        self.assertEqual(self.account.getBalance(), 1000.0)

    # 9. Invalid withdrawal amounts

    def test_invalid_withdrawal(self):

        for amount in [0.0, -100.0]:

            with self.subTest(amount=amount):

                with self.assertRaises(ValueError):
                    self.account.withdraw(amount)

                self.assertEqual(
                    self.account.getBalance(), 1000.0
                )

    # 10. Multiple operations

    def test_multiple_operations(self):

        self.account.deposit(500.0)
        self.account.withdraw(200.0)
        self.account.deposit(100.0)
        self.account.withdraw(400.0)

        self.assertEqual(self.account.getBalance(), 1000.0)

    # 11. Mocking a successful deposit

    @patch("main.logger.info")
    def test_deposit_mock(self, mock_logger):

        self.account.deposit(250.0)

        mock_logger.assert_called_once_with(
            "Deposit: %s", 250.0
        )

        self.assertEqual(self.account.getBalance(), 1250.0)

    # 12. Mocking a successful withdrawal

    @patch("main.logger.info")
    def test_withdraw_mock(self, mock_logger):

        self.account.withdraw(400.0)

        mock_logger.assert_called_once_with(
            "Withdrawal: %s", 400.0
        )

        self.assertEqual(self.account.getBalance(), 600.0)

    # 13. Failed operations must not be logged

    @patch("main.logger.info")
    def test_failed_operation_mock(self, mock_logger):

        with self.assertRaises(ValueError):
            self.account.withdraw(5000.0)

        with self.assertRaises(ValueError):
            self.account.deposit(-100.0)

        with self.assertRaises(ValueError):
            self.account.withdraw(0.0)

        mock_logger.assert_not_called()

        self.assertEqual(self.account.getBalance(), 1000.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
