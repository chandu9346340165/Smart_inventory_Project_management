
from database import get_connection
import mysql.connector


class SupplierManager:

    # 1. ADD SUPPLIER
    def add_supplier(self):

        database = None
        cursor = None

        try:
            print("\n===== ADD SUPPLIER =====")

            supplier_id = input("Enter Supplier ID: ").strip()
            supplier_name = input("Enter Supplier Name: ").strip()
            phone = input("Enter Phone Number: ").strip()
            email = input("Enter Email: ").strip()
            address = input("Enter Address: ").strip()

            if not supplier_id or not supplier_name:
                print("Supplier ID and Name are required!")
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
                INSERT INTO suppliers
                (supplier_id, supplier_name, phone, email, address)
                VALUES (%s, %s, %s, %s, %s)
            """

            values = (
                supplier_id,
                supplier_name,
                phone,
                email,
                address
            )

            cursor.execute(query, values)
            database.commit()

            print("Supplier added successfully!")

        except mysql.connector.Error as error:
            if database:
                database.rollback()

            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 2. VIEW ALL SUPPLIERS
    def view_suppliers(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = "SELECT * FROM suppliers ORDER BY supplier_id"

            cursor.execute(query)

            records = cursor.fetchall()

            if not records:
                print("No suppliers available!")
                return

            print("\n========== SUPPLIER LIST ==========")

            for supplier in records:

                print("\nSupplier ID:", supplier[0])
                print("Name:", supplier[1])
                print("Phone:", supplier[2])
                print("Email:", supplier[3])
                print("Address:", supplier[4])
                print("-----------------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 3. SEARCH SUPPLIER
    def search_supplier(self):

        database = None
        cursor = None

        try:
            print("\n===== SEARCH SUPPLIER =====")
            print("1. Search by Supplier ID")
            print("2. Search by Supplier Name")

            choice = input("Enter your choice: ")

            if choice not in ("1", "2"):
                print("Invalid choice!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            if choice == "1":

                supplier_id = input("Enter Supplier ID: ").strip()

                query = """
                    SELECT * FROM suppliers
                    WHERE supplier_id = %s
                """

                cursor.execute(query, (supplier_id,))

            else:

                supplier_name = input("Enter Supplier Name: ").strip()

                query = """
                    SELECT * FROM suppliers
                    WHERE supplier_name LIKE %s
                """

                cursor.execute(
                    query,
                    (f"%{supplier_name}%",)
                )

            records = cursor.fetchall()

            if records:

                print("\n===== SUPPLIER DETAILS =====")

                for supplier in records:
                    print("Supplier ID:", supplier[0])
                    print("Name:", supplier[1])
                    print("Phone:", supplier[2])
                    print("Email:", supplier[3])
                    print("Address:", supplier[4])
                    print("----------------------------")

            else:
                print("Supplier not found!")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 4. UPDATE SUPPLIER
    def update_supplier(self):

        database = None
        cursor = None

        try:
            supplier_id = input(
                "Enter Supplier ID to update: "
            ).strip()

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT * FROM suppliers
                WHERE supplier_id = %s
            """

            cursor.execute(query, (supplier_id,))

            supplier = cursor.fetchone()

            if supplier is None:
                print("Supplier not found!")
                return

            print("\nCurrent Supplier Details:")
            print("Name:", supplier[1])
            print("Phone:", supplier[2])
            print("Email:", supplier[3])
            print("Address:", supplier[4])

            print("\nEnter New Details")

            name = input("New Supplier Name: ").strip()
            phone = input("New Phone Number: ").strip()
            email = input("New Email: ").strip()
            address = input("New Address: ").strip()

            if not name:
                print("Supplier name cannot be empty!")
                return

            if phone and not phone.isdigit():
                print("Phone number must contain digits only!")
                return

            if len(phone) > 15:
                print("Phone number is too long!")
                return

            update_query = """
                UPDATE suppliers
                SET supplier_name = %s,
                    phone = %s,
                    email = %s,
                    address = %s
                WHERE supplier_id = %s
            """

            values = (
                name,
                phone,
                email,
                address,
                supplier_id
            )

            cursor.execute(update_query, values)
            database.commit()

            print("Supplier updated successfully!")

        except mysql.connector.Error as error:
            if database:
                database.rollback()

            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 5. DELETE SUPPLIER
    def delete_supplier(self):

        database = None
        cursor = None

        try:
            supplier_id = input(
                "Enter Supplier ID to delete: "
            ).strip()

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT * FROM suppliers
                WHERE supplier_id = %s
            """

            cursor.execute(query, (supplier_id,))

            supplier = cursor.fetchone()

            if supplier is None:
                print("Supplier not found!")
                return

            print("\nSupplier Details:")
            print("ID:", supplier[0])
            print("Name:", supplier[1])
            print("Phone:", supplier[2])

            confirmation = input(
                "\nAre you sure you want to delete? (yes/no): "
            )

            if confirmation.lower() != "yes":
                print("Deletion cancelled!")
                return

            delete_query = """
                DELETE FROM suppliers
                WHERE supplier_id = %s
            """

            cursor.execute(delete_query, (supplier_id,))
            database.commit()

            print("Supplier deleted successfully!")

        except mysql.connector.Error as error:
            if database:
                database.rollback()

            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()



