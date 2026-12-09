class Account:

    def __init__(self, account_number, customer, account_type, balance=0.0):
        self.account_number = account_number
        self.customer = customer
        self.account_type = account_type
        self.__balance = balance

    def deposit(self, amount):

        if amount > 0:
            self.__balance += amount

            print(f"\nAmount Deposited: ₹{amount:.2f}")
            print(f"New Balance: ₹{self.__balance:.2f}")

            return True

        else:
            print("\nDeposit amount must be positive!")
            return False

    def withdraw(self, amount):

        if amount <= 0:
            print("\nWithdrawal amount must be positive!")
            return False

        elif amount > self.__balance:
            print("\nInsufficient Balance!")
            return False

        else:
            self.__balance -= amount

            print(f"\nAmount Withdrawn: ₹{amount:.2f}")
            print(f"Remaining Balance: ₹{self.__balance:.2f}")

            return True

    def check_balance(self):
        print(f"\nCurrent Balance: ₹{self.__balance:.2f}")

    def get_balance(self):
        return self.__balance

    def display_account(self):

        print("\n<---------- ACCOUNT DETAILS ---------->")
        print(f"Customer Name : {self.customer.name}")
        print(f"Account Number: {self.account_number}")
        print(f"Account Type  : {self.account_type}")
        print(f"Balance       : ₹{self.__balance:.2f}")