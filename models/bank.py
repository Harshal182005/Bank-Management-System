class Bank:

    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.accounts = {}

    def create_account(self, account):

        if account.account_number in self.accounts:
            print("\nAccount already exists!")
            return False

        else:
            self.accounts[account.account_number] = account
            print("\nAccount created successfully!")
            return True

    def search_account(self, account_number):

        account = self.accounts.get(account_number)

        if account:
            account.display_account()
            return account

        else:
            print("\nAccount not found!")
            return None

    def display_all_accounts(self):

        if not self.accounts:
            print("\nNo accounts available!")

        else:
            for account in self.accounts.values():
                account.display_account()

    def delete_account(self, account_number):

        if account_number in self.accounts:
            del self.accounts[account_number]

            print("\nAccount deleted successfully!")
            return True

        else:
            print("\nAccount not found!")
            return False