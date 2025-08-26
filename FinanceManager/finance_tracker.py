# finance_tracker.py

from tracker import FinanceTracker
from utils import print_menu, get_transaction_input

def main():
    tracker = FinanceTracker()

    while True:
        print_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            amount, category, description, t_type = get_transaction_input()
            tracker.add_transaction(amount, category, description, t_type)
            print("Transaction added!")

        elif choice == "2":
            print("\nAll Transactions:")
            tracker.view_transactions()

        elif choice == "3":
            print("\n Current Balance:", tracker.view_balance())
            


        elif choice == "4":
            print("Exiting... Goodbye!")
            break

        else:
            print("Invalid option, try again!")

if __name__ == "__main__":
    main()
