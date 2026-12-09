import json
import os

from models.customer import customer
from models.accounts import Account


class FileManager:

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    FILE_PATH = os.path.join(
        BASE_DIR,
        "file_handling",
        "data",
        "accounts.json"
    )

    @staticmethod
    def save_accounts(accounts):

        os.makedirs(os.path.dirname(FileManager.FILE_PATH), exist_ok=True)

        account_data = []

        for account in accounts.values():

            data = {
                "account_number": account.account_number,
                "account_type": account.account_type,
                "balance": account.get_balance(),

                "customer": {
                    "custId": account.customer.custId,
                    "name": account.customer.name,
                    "age": account.customer.age,
                    "phoneNo": account.customer.phoneNo,
                    "address": account.customer.address
                }
            }

            account_data.append(data)

        with open(FileManager.FILE_PATH, "w") as file:
            json.dump(account_data, file, indent=4)

        print("\nAccount data saved successfully!")

    @staticmethod
    def load_accounts():

        if not os.path.exists(FileManager.FILE_PATH):
            return {}

        try:

            with open(FileManager.FILE_PATH, "r") as file:
                account_data = json.load(file)

            if not isinstance(account_data, list):
                raise ValueError("Invalid account data format.")

            accounts = {}

            for data in account_data:

                cust_data = data["customer"]

                customer_obj = customer(
                    cust_data["custId"],
                    cust_data["name"],
                    cust_data["age"],
                    cust_data["phoneNo"],
                    cust_data["address"]
                )

                account_obj = Account(
                    data["account_number"],
                    customer_obj,
                    data["account_type"],
                    data["balance"]
                )

                accounts[account_obj.account_number] = account_obj

            return accounts

        except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:

            print("\nError loading account data:", error)
            return {}