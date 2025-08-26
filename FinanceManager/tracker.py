'''# tracker.py
import os
import json
from models import Transaction

class FinanceTracker:
    def __init__(self, data_file="data/finance_data.json"):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(base_dir, data_file)

        self.transactions = []
        self.load_data()

    def add_transaction(self, amount, category, description, t_type):
        transaction = Transaction(amount, category, description, t_type)
        self.transactions.append(transaction)
        self.save_data()

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
        for t in self.transactions:
            print(f"{t.t_type.capitalize()} | {t.amount} | {t.category} | {t.description}")

    def view_balance(self):
        income = sum(t.amount for t in self.transactions if t.t_type == "income")
        expenses = sum(t.amount for t in self.transactions if t.t_type == "expense")
        balance = income - expenses

        print("\n Balance Summary")
        print("===================")
        print(f"Total Income:  {income}")
        print(f"Total Expenses: {expenses}")
        print(f"Net Balance:   {balance}")
        categories = {}
        for t in self.transactions:
            if t.category not in categories:
                categories[t.category] = 0
            if t.t_type == "income":
                categories[t.category] += t.amount
            else:
                categories[t.category] -= t.amount

        if categories:
            print("\nCategory Breakdown:")
            for cat, total in categories.items():
                print(f"  {cat}: {total}")

    def save_data(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)

        with open(self.data_file, "w") as f:
            json.dump([t.to_dict() for t in self.transactions], f, indent=4)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                data = json.load(f)
                self.transactions = [Transaction(**d) for d in data]'''


import os
import json
import csv
from models import Transaction

class FinanceTracker:
    def __init__(self, data_file="data/finance_data.json"):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.data_file = os.path.join(base_dir, data_file)
        self.transactions = []
        self.load_data()

    def add_transaction(self, amount, category, description, t_type):
        transaction = Transaction(amount, category, description, t_type)
        self.transactions.append(transaction)
        self.save_data()

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found.")
        for t in self.transactions:
            print(f"{t.t_type.capitalize()} | {t.amount} | {t.category} | {t.description}")

    def view_balance(self):
        income = sum(t.amount for t in self.transactions if t.t_type == "income")
        expenses = sum(t.amount for t in self.transactions if t.t_type == "expense")
        balance = income - expenses

        summary = []
        summary.append("\n💰 Balance Summary")
        summary.append("===================")
        summary.append(f"Total Income:   {income}")
        summary.append(f"Total Expenses: {expenses}")
        summary.append(f"Net Balance:    {balance}")

        # Category breakdown
        categories = {}
        for t in self.transactions:
            if t.category not in categories:
                categories[t.category] = 0
            if t.t_type == "income":
                categories[t.category] += t.amount
            else:
                categories[t.category] -= t.amount

        if categories:
            summary.append("\n📊 Category Breakdown:")
            for cat, total in categories.items():
                summary.append(f"  {cat}: {total}")

        # Print
        print("\n".join(summary))

        # Save TXT + CSV
        self.save_summary(summary, categories, income, expenses, balance)

    def save_summary(self, summary, categories, income, expenses, balance):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        data_dir = os.path.join(base_dir, "data")
        os.makedirs(data_dir, exist_ok=True)

        # Save to TXT
        txt_file = os.path.join(data_dir, "balance_summary.txt")
        with open(txt_file, "w", encoding="utf-8") as f:
            f.write("\n".join(summary))

        # Save to CSV
        csv_file = os.path.join(data_dir, "balance_summary.csv")
        with open(csv_file, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Metric", "Amount"])
            writer.writerow(["Total Income", income])
            writer.writerow(["Total Expenses", expenses])
            writer.writerow(["Net Balance", balance])

            writer.writerow([])
            writer.writerow(["Category", "Net Amount"])
            for cat, total in categories.items():
                writer.writerow([cat, total])

        print(f"\n📁 Summary saved to: {txt_file} and {csv_file}")

    def save_data(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, "w") as f:
            json.dump([t.to_dict() for t in self.transactions], f, indent=4)

    def load_data(self):
        if os.path.exists(self.data_file):
            with open(self.data_file, "r") as f:
                try:
                    data = json.load(f)
                    self.transactions = [Transaction(**d) for d in data]
                except json.JSONDecodeError:
                    self.transactions = []

