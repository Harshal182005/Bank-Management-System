
import mysql.connector


class User:

    def __init__(self, name, age, email):
        self.name = name
        self.age = age
        self.email = email

    def connect_db(self):
        return mysql.connector.connect(
            host="localhost",
            user="root",
            password="root",
            database="batch1342"
        )

    def menu(self):

        while True:
            print("\n----- STUDENT MANAGEMENT SYSTEM -----")
            print("1. Insertion")
            print("2. Read")
            print("3. Update")
            print("4. Delete")
            print("5. Exit")

            choice = int(input("Enter your choice: "))

            match choice:

                case 1:
                    name = input("Enter name: ")
                    age = int(input("Enter age: "))
                    email = input("Enter email: ")
                    self.insertion(name, age, email)

                case 2:
                    self.read_data()

                case 3:
                    email = input("Enter email: ")
                    new_name = input("Enter new name: ")
                    new_age = int(input("Enter new age: "))
                    self.update(email, new_name, new_age)

                case 4:
                    email = input("Enter email: ")
                    self.deletion(email)

                case 5:
                    print("Thank you!")
                    break

                case _:
                    print("Invalid choice")

    def insertion(self, name, age, email):
        db = self.connect_db()
        cursor = db.cursor()

        query = "INSERT INTO student (name, age, email) VALUES (%s, %s, %s)"
        cursor.execute(query, (name, age, email))
        db.commit()

        print("Data inserted successfully")
        cursor.close()
        db.close()

    def read_data(self):
        db = self.connect_db()
        cursor = db.cursor()

        cursor.execute("SELECT * FROM student")

        for row in cursor.fetchall():
            print(row)

        cursor.close()
        db.close()

    def update(self, email, new_name, new_age):
        db = self.connect_db()
        cursor = db.cursor()

        query = "UPDATE student SET name = %s, age = %s WHERE email = %s"
        cursor.execute(query, (new_name, new_age, email))
        db.commit()

        print("Data updated successfully")
        cursor.close()
        db.close()

    def deletion(self, email):
        db = self.connect_db()
        cursor = db.cursor()

        cursor.execute("DELETE FROM student WHERE email = %s", (email,))
        db.commit()

        print("Data deleted successfully")
        cursor.close()
        db.close()


user1 = User("", 0, "")
user1.menu()
