
from database import get_connection
import mysql.connector


class CustomerManager:

    # 1. ADD CUSTOMER
    def add_customer(self):

        database = None
        cursor = None

        try:
            print("\n===== ADD CUSTOMER =====")

            customer_id = input("Enter Customer ID: ").strip()
            customer_name = input("Enter Customer Name: ").strip()
            phone = input("Enter Phone Number: ").strip()
            email = input("Enter Email: ").strip()
            address = input("Enter Address: ").strip()

            if not customer_id or not customer_name:
                print("Customer ID and Name are required!")
                return

            if phone and not phone.isdigit():
                print("Phone number must contain digits only!")
                return

            if len(phone) > 15:
                print("Phone number is too long!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                INSERT INTO customers
                (customer_id, customer_name, phone, email, address)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                customer_id,
                customer_name,
                phone,
                email,
                address
            )

            cursor.execute(query, values)
            database.commit()

            print("Customer added successfully!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 2. VIEW ALL CUSTOMERS
    def view_customers(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT * FROM customers
                ORDER BY customer_id
            """

            cursor.execute(query)

            records = cursor.fetchall()

            if not records:
                print("No customers available!")
                return

            print("\n========== CUSTOMER LIST ==========")

            for customer in records:

                print("\nCustomer ID:", customer[0])
                print("Name:", customer[1])
                print("Phone:", customer[2])
                print("Email:", customer[3])
                print("Address:", customer[4])

                print("-----------------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 3. SEARCH CUSTOMER
    def search_customer(self):

        database = None
        cursor = None

        try:
            print("\n===== SEARCH CUSTOMER =====")
            print("1. Search by Customer ID")
            print("2. Search by Customer Name")

            choice = input("Enter your choice: ")

            if choice not in ("1", "2"):
                print("Invalid choice!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            if choice == "1":

                customer_id = input(
                    "Enter Customer ID: "
                ).strip()

                query = """
                    SELECT * FROM customers
                    WHERE customer_id = %s
                """

                cursor.execute(query, (customer_id,))

            else:

                customer_name = input(
                    "Enter Customer Name: "
                ).strip()

                query = """
                    SELECT * FROM customers
                    WHERE customer_name LIKE %s
                """

                cursor.execute(
                    query,
                    (f"%{customer_name}%",)
                )

            records = cursor.fetchall()

            if records:

                print("\n===== CUSTOMER DETAILS =====")

                for customer in records:

                    print("Customer ID:", customer[0])
                    print("Name:", customer[1])
                    print("Phone:", customer[2])
                    print("Email:", customer[3])
                    print("Address:", customer[4])

                    print("----------------------------")

            else:
                print("Customer not found!")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 4. UPDATE CUSTOMER
    def update_customer(self):

        database = None
        cursor = None

        try:
            customer_id = input(
                "Enter Customer ID to update: "
            ).strip()

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT * FROM customers
                WHERE customer_id = %s
            """

            cursor.execute(query, (customer_id,))

            customer = cursor.fetchone()

            if customer is None:
                print("Customer not found!")
                return

            print("\nCurrent Customer Details:")
            print("Name:", customer[1])
            print("Phone:", customer[2])
            print("Email:", customer[3])
            print("Address:", customer[4])

            print("\nEnter New Details")

            name = input("New Customer Name: ").strip()
            phone = input("New Phone Number: ").strip()
            email = input("New Email: ").strip()
            address = input("New Address: ").strip()

            if not name:
                print("Customer name cannot be empty!")
                return

            if phone and not phone.isdigit():
                print("Phone number must contain digits only!")
                return

            if len(phone) > 15:
                print("Phone number is too long!")
                return

            update_query = """
                UPDATE customers
                SET customer_name = %s,
                    phone = %s,
                    email = %s,
                    address = %s
                WHERE customer_id = %s
            """

            values = (
                name,
                phone,
                email,
                address,
                customer_id
            )

            cursor.execute(update_query, values)
            database.commit()

            print("Customer updated successfully!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 5. DELETE CUSTOMER
    def delete_customer(self):

        database = None
        cursor = None

        try:
            customer_id = input(
                "Enter Customer ID to delete: "
            ).strip()

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT * FROM customers
                WHERE customer_id = %s
            """

            cursor.execute(query, (customer_id,))

            customer = cursor.fetchone()

            if customer is None:
                print("Customer not found!")
                return

            print("\nCustomer Details:")
            print("ID:", customer[0])
            print("Name:", customer[1])
            print("Phone:", customer[2])

            confirmation = input(
                "\nAre you sure you want to delete? (yes/no): "
            )

            if confirmation.lower() != "yes":
                print("Deletion cancelled!")
                return

            delete_query = """
                DELETE FROM customers
                WHERE customer_id = %s
            """

            cursor.execute(delete_query, (customer_id,))
            database.commit()

            print("Customer deleted successfully!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()



