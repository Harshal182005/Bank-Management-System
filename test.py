
from models.customer import customer
from models.accounts import Account
from models.bank import Bank

# Create bank
bank = Bank("Harshal's Bank")

# Create customers
customer1 = customer(101, "Harshal", 21, "9876543210", "Pune")
customer2 = customer(102, "Sahil", 22, "9876543211", "Mumbai")

# Create accounts
account1 = Account(1001, customer1, "Savings", 5000)
account2 = Account(1002, customer2, "Current", 10000)

# Add accounts to bank
bank.create_account(account1)
bank.create_account(account2)

# Display all accounts
bank.display_all_accounts()

# Search account
bank.search_account(1001)

# Delete account
bank.delete_account(1002)
