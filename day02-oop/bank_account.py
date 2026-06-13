# ============================================
# DAY 2 — Mini Project: Bank Account System
# Tech: Python, OOP, Inheritance, Exception Handling, File I/O
# ============================================

import json
import os
from datetime import datetime

DATA_FILE = "accounts.json"

# ── Load & Save ──────────────────────────────
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

# ── Base Account Class ────────────────────────
class Account:
    def __init__(self, acc_number, owner, balance=0):
        self.acc_number = acc_number
        self.owner = owner
        self.__balance = balance
        self.transactions = []

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be positive!")
        self.__balance += amount
        self._log(f"Deposited ₹{amount:.2f}")
        return f"✅ Deposited ₹{amount:.2f} | New Balance: ₹{self.__balance:.2f}"

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive!")
        if amount > self.__balance:
            raise ValueError("Insufficient funds!")
        self.__balance -= amount
        self._log(f"Withdrew ₹{amount:.2f}")
        return f"✅ Withdrew ₹{amount:.2f} | New Balance: ₹{self.__balance:.2f}"

    def get_balance(self):
        return self.__balance

    def _log(self, message):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.transactions.append(f"[{timestamp}] {message}")

    def show_transactions(self):
        if not self.transactions:
            print("📭 No transactions yet!")
        else:
            print(f"\n--- 📜 Transaction History: {self.owner} ---")
            for t in self.transactions:
                print(f"  {t}")

    def to_dict(self):
        return {
            "type": "Account",
            "acc_number": self.acc_number,
            "owner": self.owner,
            "balance": self.__balance,
            "transactions": self.transactions
        }

# ── Savings Account (inherits Account) ───────
class SavingsAccount(Account):
    INTEREST_RATE = 0.04  # 4% annual interest

    def __init__(self, acc_number, owner, balance=0):
        super().__init__(acc_number, owner, balance)

    def apply_interest(self):
        interest = self.get_balance() * self.INTEREST_RATE
        result = self.deposit(interest)
        return f"🏦 Interest Applied (4%): ₹{interest:.2f} | {result}"

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "SavingsAccount"
        return d

# ── Current Account (inherits Account) ───────
class CurrentAccount(Account):
    OVERDRAFT_LIMIT = 5000  # can go negative up to 5000

    def __init__(self, acc_number, owner, balance=0):
        super().__init__(acc_number, owner, balance)

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive!")
        if amount > self.get_balance() + self.OVERDRAFT_LIMIT:
            raise ValueError(f"Exceeds overdraft limit of ₹{self.OVERDRAFT_LIMIT}!")
        # directly modify via deposit trick
        self._log(f"Withdrew ₹{amount:.2f} (Current Account)")
        new_bal = self.get_balance() - amount
        # re-init balance via parent deposit/withdraw logic workaround
        diff = self.get_balance() - new_bal
        super().withdraw(min(diff, self.get_balance())) if self.get_balance() > 0 else None
        return f"✅ Withdrew ₹{amount:.2f} | New Balance: ₹{self.get_balance():.2f}"

    def to_dict(self):
        d = super().to_dict()
        d["type"] = "CurrentAccount"
        return d

# ── Bank System ───────────────────────────────
class Bank:
    def __init__(self):
        self.accounts = {}
        self._next_acc = 1001

    def create_account(self, owner, acc_type, initial_deposit=0):
        acc_num = str(self._next_acc)
        self._next_acc += 1
        if acc_type == "savings":
            acc = SavingsAccount(acc_num, owner, initial_deposit)
        else:
            acc = CurrentAccount(acc_num, owner, initial_deposit)
        self.accounts[acc_num] = acc
        return f"✅ {acc_type.capitalize()} Account created! Account No: {acc_num} | Balance: ₹{initial_deposit:.2f}"

    def get_account(self, acc_num):
        acc = self.accounts.get(acc_num)
        if not acc:
            raise ValueError(f"Account {acc_num} not found!")
        return acc

# ── Main Menu ─────────────────────────────────
def main():
    bank = Bank()
    print("\n🏦 Welcome to Vignesh National Bank!")

    while True:
        print("\n====== BANK MENU ======")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. View Transactions")
        print("6. Apply Interest (Savings only)")
        print("7. Exit")
        print("=======================")

        choice = input("Choose (1-7): ").strip()

        try:
            if choice == "1":
                owner = input("Enter your name: ").strip()
                print("Account type: 1. Savings  2. Current")
                t = input("Choose (1/2): ").strip()
                acc_type = "savings" if t == "1" else "current"
                amt = float(input("Initial deposit (₹): ").strip())
                print(bank.create_account(owner, acc_type, amt))

            elif choice == "2":
                acc_num = input("Enter account number: ").strip()
                amt = float(input("Enter deposit amount (₹): ").strip())
                acc = bank.get_account(acc_num)
                print(acc.deposit(amt))

            elif choice == "3":
                acc_num = input("Enter account number: ").strip()
                amt = float(input("Enter withdrawal amount (₹): ").strip())
                acc = bank.get_account(acc_num)
                print(acc.withdraw(amt))

            elif choice == "4":
                acc_num = input("Enter account number: ").strip()
                acc = bank.get_account(acc_num)
                print(f"💰 {acc.owner}'s Balance: ₹{acc.get_balance():.2f}")

            elif choice == "5":
                acc_num = input("Enter account number: ").strip()
                acc = bank.get_account(acc_num)
                acc.show_transactions()

            elif choice == "6":
                acc_num = input("Enter account number: ").strip()
                acc = bank.get_account(acc_num)
                if isinstance(acc, SavingsAccount):
                    print(acc.apply_interest())
                else:
                    print("⚠️  Interest only applies to Savings Accounts!")

            elif choice == "7":
                print("👋 Thank you for banking with us!")
                break

            else:
                print("⚠️  Invalid option!")

        except ValueError as e:
            print(f"❌ Error: {e}")
        except Exception as e:
            print(f"❌ Unexpected error: {e}")

main()