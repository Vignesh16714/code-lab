# ============================================
# DAY 1 — Bonus Project: Personal Expense Tracker
# Tech: Python, File I/O, CSV, Functions, Loops
# ============================================

import csv
import os
from datetime import datetime

FILENAME = "expenses.csv"

CATEGORIES = [
    "Food", "Transport", "Shopping",
    "Entertainment", "Health", "Education", "Other"
]

# ── Initialize CSV file with headers if not exists ──
def initialize_file():
    if not os.path.exists(FILENAME):
        with open(FILENAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Description", "Amount"])

# ── Load all expenses from CSV ──
def load_expenses():
    expenses = []
    with open(FILENAME, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append(row)
    return expenses

# ── Save one expense to CSV ──
def save_expense(date, category, description, amount):
    with open(FILENAME, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([date, category, description, amount])

# ── Add a new expense ──
def add_expense():
    print("\n--- Add Expense ---")
    print("Categories:")
    for i, cat in enumerate(CATEGORIES, 1):
        print(f"  {i}. {cat}")

    while True:
        choice = input("Choose category (1-7): ").strip()
        if choice.isdigit() and 1 <= int(choice) <= 7:
            category = CATEGORIES[int(choice) - 1]
            break
        print("⚠️  Invalid choice! Enter 1-7.")

    description = input("Enter description: ").strip()

    while True:
        amount = input("Enter amount (₹): ").strip()
        try:
            amount = float(amount)
            if amount <= 0:
                raise ValueError
            break
        except ValueError:
            print("⚠️  Enter a valid positive amount!")

    date = datetime.now().strftime("%Y-%m-%d %H:%M")
    save_expense(date, category, description, round(amount, 2))
    print(f"✅ Expense of ₹{amount:.2f} added under '{category}'!")

# ── View all expenses ──
def view_expenses():
    expenses = load_expenses()
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return

    print("\n--- 📋 All Expenses ---")
    print(f"{'Date':<20} {'Category':<15} {'Description':<20} {'Amount':>10}")
    print("-" * 68)
    total = 0
    for e in expenses:
        print(f"{e['Date']:<20} {e['Category']:<15} {e['Description']:<20} ₹{float(e['Amount']):>9.2f}")
        total += float(e['Amount'])
    print("-" * 68)
    print(f"{'TOTAL':<55} ₹{total:>9.2f}")

# ── Summary by category ──
def category_summary():
    expenses = load_expenses()
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return

    summary = {}
    total = 0
    for e in expenses:
        cat = e['Category']
        amt = float(e['Amount'])
        summary[cat] = summary.get(cat, 0) + amt
        total += amt

    print("\n--- 📊 Spending Summary by Category ---")
    print(f"{'Category':<20} {'Amount':>10} {'% of Total':>12}")
    print("-" * 45)
    for cat, amt in sorted(summary.items(), key=lambda x: x[1], reverse=True):
        pct = (amt / total) * 100
        bar = "█" * int(pct / 5)
        print(f"{cat:<20} ₹{amt:>9.2f} {pct:>10.1f}%  {bar}")
    print("-" * 45)
    print(f"{'TOTAL':<20} ₹{total:>9.2f}")

# ── Highest spending day ──
def highest_spending_day():
    expenses = load_expenses()
    if not expenses:
        print("\n📭 No expenses recorded yet!")
        return

    day_totals = {}
    for e in expenses:
        day = e['Date'].split(" ")[0]
        day_totals[day] = day_totals.get(day, 0) + float(e['Amount'])

    top_day = max(day_totals, key=day_totals.get)
    print(f"\n🏆 Highest Spending Day: {top_day} → ₹{day_totals[top_day]:.2f}")

# ── Delete all expenses ──
def reset_expenses():
    confirm = input("\n⚠️  Are you sure you want to delete ALL expenses? (yes/no): ").strip().lower()
    if confirm == "yes":
        with open(FILENAME, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["Date", "Category", "Description", "Amount"])
        print("🗑️  All expenses deleted!")
    else:
        print("❌ Reset cancelled.")

# ── Main Menu ──
def main():
    initialize_file()
    print("\n💰 Welcome to Personal Expense Tracker!")

    while True:
        print("\n====== Expense Tracker ======")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Category Summary")
        print("4. Highest Spending Day")
        print("5. Reset All Expenses")
        print("6. Exit")
        print("=============================")

        choice = input("Choose an option (1-6): ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            category_summary()
        elif choice == "4":
            highest_spending_day()
        elif choice == "5":
            reset_expenses()
        elif choice == "6":
            print("👋 Goodbye! Keep tracking your expenses!")
            break
        else:
            print("⚠️  Invalid option! Choose 1-6.")

main()