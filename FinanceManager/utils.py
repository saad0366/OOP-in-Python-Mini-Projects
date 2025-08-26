# utils.py

def print_menu():
    print("\n=== Finance Tracker ===")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. View Balance")
    print("4. Exit")
    print("========================")

def get_transaction_input():
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")
    t_type = input("Type (income/expense): ").lower()
    return amount, category, description, t_type
