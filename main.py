import os

from models.customer import customer
from models.accounts import Account
from models.bank import Bank
from file_handling.file_manager import FileManager


bank = Bank("Harshal's Bank")

# Load previously saved accounts
bank.accounts = FileManager.load_accounts()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def create_account():

    print("\n========== CREATE NEW ACCOUNT ==========")

    try:

        cust_id = int(input("Enter Customer ID: "))
        name = input("Enter Customer Name: ")
        age = int(input("Enter Customer Age: "))
        phone_no = input("Enter Customer Phone Number: ")
        address = input("Enter Customer Address: ")

        acc_no = int(input("Enter Account Number: "))

        if acc_no in bank.accounts:
            print("\nAccount number already exists!")
            return

        acc_type = input(
            "Enter Account Type (Savings/Current): "
        ).strip().capitalize()

        if acc_type not in ["Savings", "Current"]:
            print("\nInvalid Account Type!")
            return

        initial_balance = float(input("Enter Initial Balance: "))

        if initial_balance < 0:
            print("\nInitial balance cannot be negative!")
            return

        customer_obj = customer(
            cust_id,
            name,
            age,
            phone_no,
            address
        )

        account_obj = Account(
            acc_no,
            customer_obj,
            acc_type,
            initial_balance
        )

        if bank.create_account(account_obj):
            FileManager.save_accounts(bank.accounts)

    except ValueError:
        print("\nInvalid input! Please enter correct values.")


def deposit_money():

    print("\n========== DEPOSIT MONEY ==========")

    try:

        acc_no = int(input("Enter Account Number: "))

        account = bank.accounts.get(acc_no)

        if account:

            amount = float(input("Enter Deposit Amount: "))

            if account.deposit(amount):
                FileManager.save_accounts(bank.accounts)

        else:
            print("\nAccount not found!")

    except ValueError:
        print("\nPlease enter a valid amount!")


def withdraw_money():

    print("\n========== WITHDRAW MONEY ==========")

    try:

        acc_no = int(input("Enter Account Number: "))

        account = bank.accounts.get(acc_no)

        if account:

            amount = float(input("Enter Withdrawal Amount: "))

            if account.withdraw(amount):
                FileManager.save_accounts(bank.accounts)

        else:
            print("\nAccount not found!")

    except ValueError:
        print("\nPlease enter a valid amount!")


def check_balance():

    print("\n========== CHECK BALANCE ==========")

    try:

        acc_no = int(input("Enter Account Number: "))

        account = bank.accounts.get(acc_no)

        if account:
            account.check_balance()

        else:
            print("\nAccount not found!")

    except ValueError:
        print("\nInvalid account number!")


def search_account():

    print("\n========== SEARCH ACCOUNT ==========")

    try:

        acc_no = int(input("Enter Account Number: "))

        bank.search_account(acc_no)

    except ValueError:
        print("\nInvalid account number!")


def display_all_accounts():

    print("\n========== ALL BANK ACCOUNTS ==========")

    bank.display_all_accounts()


def delete_account():

    print("\n========== DELETE ACCOUNT ==========")

    try:

        acc_no = int(input("Enter Account Number: "))

        if bank.delete_account(acc_no):
            FileManager.save_accounts(bank.accounts)

    except ValueError:
        print("\nInvalid account number!")


def main():

    while True:

        clear_screen()

        print("\n")
        print("=" * 45)
        print("       WELCOME TO HARSHAL'S BANK")
        print("=" * 45)

        print("\n             MAIN MENU")
        print("-" * 45)

        print("  1. Create New Account")
        print("  2. Deposit Money")
        print("  3. Withdraw Money")
        print("  4. Check Balance")
        print("  5. Search Account")
        print("  6. Display All Accounts")
        print("  7. Delete Account")
        print("  8. Exit")

        print("-" * 45)

        choice = input("\nEnter Your Choice (1-8): ")

        if choice == "1":
            create_account()

        elif choice == "2":
            deposit_money()

        elif choice == "3":
            withdraw_money()

        elif choice == "4":
            check_balance()

        elif choice == "5":
            search_account()

        elif choice == "6":
            display_all_accounts()

        elif choice == "7":
            delete_account()

        elif choice == "8":

            print("\nThank you for using Harshal's Bank!")
            print("Have a nice day!")

            break

        else:
            print("\nInvalid choice! Please select between 1-8.")

        input("\nPress Enter to return to Main Menu...")


if __name__ == "__main__":
    main()