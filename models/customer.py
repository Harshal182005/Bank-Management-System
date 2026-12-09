class customer:

    def __init__(self, custId, name, age, phoneNo, address):
        self.custId = custId
        self.name = name
        self.age = age
        self.phoneNo = phoneNo
        self.address = address

    def display_cust(self):
        print("\n<---------- CUSTOMER DETAILS ---------->")
        print(f"Customer ID : {self.custId}")
        print(f"Name        : {self.name}")
        print(f"Age         : {self.age}")
        print(f"Phone       : {self.phoneNo}")
        print(f"Address     : {self.address}")