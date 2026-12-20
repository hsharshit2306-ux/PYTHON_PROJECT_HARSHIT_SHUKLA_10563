# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 3
# Question: 3.1 - Multi-Account Banking Application

from datetime import datetime


class BankAccount:
    total_accounts = 0          # class variable
    interest_rate = 4.0         # class variable (% per year)

    def __init__(self, account_number, holder, opening_balance=0.0):
        self._account_number = account_number   # protected
        self.holder = holder
        self.__balance = float(opening_balance) # private
        self.history = []
        BankAccount.total_accounts += 1
        self._log("OPEN", opening_balance)

    # ---- properties / helpers ----
    @property
    def account_number(self):
        return self._account_number

    @property
    def balance(self):
        return self.__balance

    def _log(self, kind, amount):
        stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.history.append(f"{stamp} | {kind:<12} | {amount:>10.2f} | Bal: {self.__balance:.2f}")

    # ---- operations ----
    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self._log("DEPOSIT", amount)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:      # overdraft protection
            raise ValueError(f"Insufficient funds (balance {self.__balance:.2f}).")
        self.__balance -= amount
        self._log("WITHDRAW", amount)

    def transfer(self, other, amount):
        if other is self:
            raise ValueError("Cannot transfer to the same account.")
        self.withdraw(amount)
        other.deposit(amount)
        self.history[-1] = self.history[-1].replace("WITHDRAW", f"TRF->{other.account_number[-4:]}")
        other.history[-1] = other.history[-1].replace("DEPOSIT", f"TRF<-{self.account_number[-4:]}")

    def yearly_interest(self):
        return round(self.__balance * BankAccount.interest_rate / 100, 2)

    @classmethod
    def update_interest_rate(cls, new_rate):
        if new_rate < 0:
            raise ValueError("Rate cannot be negative.")
        cls.interest_rate = new_rate

    @staticmethod
    def validate_account_number(number):
        return number.isdigit() and len(number) == 10

    def __str__(self):
        return f"[{self._account_number}] {self.holder:<12} Balance: {self.__balance:>10.2f}"


def find(accounts, prompt="Account number: "):
    number = input(prompt).strip()
    if number not in accounts:
        raise KeyError("Account not found.")
    return accounts[number]


def read_amount(prompt="Amount: "):
    try:
        return float(input(prompt))
    except ValueError:
        raise ValueError("Amount must be a number.")


def main():
    accounts = {}
    while True:
        print("\n=== BANK MENU ===")
        print("1.Create 2.Deposit 3.Withdraw 4.Transfer 5.Statement")
        print("6.List all 7.Update interest rate 0.Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                num = input("New 10-digit account number: ").strip()
                if not BankAccount.validate_account_number(num):
                    print("  Invalid account number (need exactly 10 digits).")
                elif num in accounts:
                    print("  Account already exists.")
                else:
                    name = input("Holder name: ").strip()
                    opening = read_amount("Opening balance: ")
                    accounts[num] = BankAccount(num, name, opening)
                    print("  Account created.")
            elif ch == "2":
                acc = find(accounts); acc.deposit(read_amount()); print("  ", acc)
            elif ch == "3":
                acc = find(accounts); acc.withdraw(read_amount()); print("  ", acc)
            elif ch == "4":
                src = find(accounts, "From account: ")
                dst = find(accounts, "To account: ")
                src.transfer(dst, read_amount())
                print("  Transfer successful.\n ", src, "\n ", dst)
            elif ch == "5":
                acc = find(accounts)
                print("\n".join(acc.history))
            elif ch == "6":
                for acc in accounts.values():
                    print(acc, f"| yearly interest: {acc.yearly_interest()}")
                print(f"Total accounts: {BankAccount.total_accounts} | Rate: {BankAccount.interest_rate}%")
            elif ch == "7":
                BankAccount.update_interest_rate(read_amount("New rate %: "))
                print("  Rate updated to", BankAccount.interest_rate)
            elif ch == "0":
                print("Thank you for banking with us!")
                break
            else:
                print("  Invalid choice.")
        except (ValueError, KeyError) as err:
            print("  Error:", err.args[0])


if __name__ == "__main__":
    main()