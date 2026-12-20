"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 3 - Object-Oriented Programming in Python
Question Number: 3.1 - Multi-Account Banking Application
"""


class BankAccount:
    total_accounts = 0
    interest_rate = 4.5  # annual percentage

    def __init__(self, acc_no: str, holder_name: str, initial_balance: float = 0.0):
        if not self.validate_account_number(acc_no):
            raise ValueError("Account number must be numeric and 6 to 12 digits long.")
        self._acc_no = acc_no            # protected
        self.holder_name = holder_name
        self.__balance = initial_balance  # private
        self.history = [f"Account opened with balance: {initial_balance:.2f}"]
        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account_number(acc_no: str) -> bool:
        return acc_no.isdigit() and 6 <= len(acc_no) <= 12

    @classmethod
    def update_interest_rate(cls, new_rate: float) -> None:
        if new_rate <= 0:
            raise ValueError("Interest rate must be positive.")
        cls.interest_rate = new_rate

    def get_balance(self) -> float:
        return self.__balance

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            print("Deposit amount must be positive.")
            return
        self.__balance += amount
        self.history.append(f"Deposited: +{amount:.2f} | Balance: {self.__balance:.2f}")
        print(f"Deposited {amount:.2f}. New balance: {self.__balance:.2f}")

    def withdraw(self, amount: float, overdraft_limit: float = 0.0) -> bool:
        if amount <= 0:
            print("Withdrawal amount must be positive.")
            return False
        if amount > self.__balance + overdraft_limit:
            print("Insufficient funds (overdraft limit exceeded).")
            return False
        self.__balance -= amount
        self.history.append(f"Withdrew: -{amount:.2f} | Balance: {self.__balance:.2f}")
        print(f"Withdrew {amount:.2f}. New balance: {self.__balance:.2f}")
        return True

    def transfer(self, target_account: "BankAccount", amount: float) -> None:
        if self.withdraw(amount):
            target_account.deposit(amount)
            self.history.append(f"Transferred {amount:.2f} to {target_account._acc_no}")
            target_account.history.append(f"Received {amount:.2f} from {self._acc_no}")
            print("Transfer completed successfully.")

    def show_details(self) -> None:
        print(f"Account: {self._acc_no} | Holder: {self.holder_name} | Balance: {self.__balance:.2f} | Rate: {BankAccount.interest_rate}%")
        print("Recent History:", self.history[-3:])


def main():
    accounts = {}
    while True:
        print(f"\n=== Banking System (Accounts: {BankAccount.total_accounts}, Interest: {BankAccount.interest_rate}%) ===")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transfer Between Accounts")
        print("5. View Account Details")
        print("6. Update Global Interest Rate")
        print("7. Exit")

        ch = input("Choose (1-7): ").strip()
        if ch == "7":
            break
        elif ch == "1":
            acc_no = input("Account Number (6-12 digits): ").strip()
            name = input("Holder Name: ").strip()
            bal = float(input("Initial Balance: ").strip())
            try:
                accounts[acc_no] = BankAccount(acc_no, name, bal)
                print("Account created successfully.")
            except ValueError as e:
                print("Error:", e)
        elif ch == "2":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                amt = float(input("Amount to deposit: ").strip())
                accounts[acc_no].deposit(amt)
            else:
                print("Account not found.")
        elif ch == "3":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                amt = float(input("Amount to withdraw: ").strip())
                accounts[acc_no].withdraw(amt)
            else:
                print("Account not found.")
        elif ch == "4":
            src = input("From Account: ").strip()
            dst = input("To Account: ").strip()
            if src in accounts and dst in accounts:
                amt = float(input("Transfer amount: ").strip())
                accounts[src].transfer(accounts[dst], amt)
            else:
                print("One or both accounts not found.")
        elif ch == "5":
            acc_no = input("Account Number: ").strip()
            if acc_no in accounts:
                accounts[acc_no].show_details()
            else:
                print("Account not found.")
        elif ch == "6":
            rate = float(input("Enter new bank interest rate (%): ").strip())
            BankAccount.update_interest_rate(rate)
            print("Interest rate updated.")
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
