
from database import get_connection
import mysql.connector


class ProductManager:

    def add_product(self):

        database = None
        cursor = None

        try:
            # Get product details
            product_id = input("Enter Product ID: ")
            product_name = input("Enter Product Name: ")
            category = input("Enter Category: ")

            price = float(input("Enter Price: "))
            quantity = int(input("Enter Quantity: "))
            minimum_stock = int(input("Enter Minimum Stock: "))

            # Basic validation
            if not product_id.strip() or not product_name.strip():
                print("Product ID and name are required!")
                return

            if price <= 0 or quantity < 0 or minimum_stock < 0:
                print("Invalid price or stock quantity!")
                return

            # Database connection
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # SQL query
            query = """
                INSERT INTO products
                (product_id, product_name, category,
                 price, quantity, minimum_stock)
                VALUES (%s, %s, %s, %s, %s, %s)
            """

            values = (
                product_id,
                product_name,
                category,
                price,
                quantity,
                minimum_stock
            )

            cursor.execute(query, values)

            database.commit()

            print("Product added successfully!")

        except ValueError:
            print("Please enter valid numeric values!")

        except mysql.connector.Error as error:
            if database:
                database.rollback()

            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database:
                database.close()

    
    def view_products(self):

        database = None
        cursor = None

        try:
            # Connect to database
            database = get_connection()

            if database is None:
               return

            cursor = database.cursor()

            # SQL query
            query = "SELECT * FROM products"

            cursor.execute(query)

            # Retrieve all records
            records = cursor.fetchall()

            if not records:
               print("No products available!")
               return

            # Display products
            print("\n========== PRODUCT LIST ==========")

            print(f"{'ID':<10}{'NAME':<15}{'CATEGORY':<15}{'PRICE':<12}{'STOCK':<10}")

            for product in records:
                print(
                    f"{product[0]:<10}"
                    f"{product[1]:<15}"
                    f"{product[2]:<15}"
                    f"{product[3]:<12}"
                    f"{product[4]:<10}"
            )

                print("==================================")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database:
                database.close()
                
    def search_product(self):

        database = None
        cursor = None

        try:
            print("\n===== SEARCH PRODUCT =====")
            print("1. Search by Product ID")
            print("2. Search by Product Name")

            choice = input("Enter your choice: ")

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            if choice == "1":

                product_id = input("Enter Product ID: ")

                query = """
                    SELECT * FROM products
                    WHERE product_id = %s
                """

                cursor.execute(query, (product_id,))

            elif choice == "2":

                product_name = input("Enter Product Name: ")

                query = """
                    SELECT * FROM products
                    WHERE product_name LIKE %s
                """

                cursor.execute(query, (f"%{product_name}%",))

            else:
                print("Invalid choice!")
                return

            records = cursor.fetchall()

            if records:
                print("\n===== PRODUCT DETAILS =====")

                for product in records:
                    print("Product ID:", product[0])
                    print("Product Name:", product[1])
                    print("Category:", product[2])
                    print("Price:", product[3])
                    print("Quantity:", product[4])
                    print("Minimum Stock:", product[5])
                    print("--------------------------")

            else:
                print("Product not found!")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database:
                database.close()


    def update_product(self):

        database = None
        cursor = None

        try:
            product_id = input("Enter Product ID to update: ")

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Check whether product exists
            query = """
                SELECT * FROM products
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))
            product = cursor.fetchone()

            if product is None:
                print("Product not found!")
                return

            print("\nCurrent Product Details:")
            print("Name:", product[1])
            print("Category:", product[2])
            print("Price:", product[3])
            print("Quantity:", product[4])
            print("Minimum Stock:", product[5])

            # Get updated details
            print("\nEnter New Details")

            name = input("Enter New Name: ")
            category = input("Enter New Category: ")
            price = float(input("Enter New Price: "))
            quantity = int(input("Enter New Quantity: "))
            minimum_stock = int(input("Enter New Minimum Stock: "))

            # Validate details
            if not name.strip():
                print("Product name cannot be empty!")
                return

            if price <= 0 or quantity < 0 or minimum_stock < 0:
                print("Invalid product details!")
                return

            # Update query
            update_query = """
                UPDATE products
                SET product_name = %s,
                    category = %s,
                    price = %s,
                    quantity = %s,
                    minimum_stock = %s
                WHERE product_id = %s
            """

            values = (
                name,
                category,
                price,
                quantity,
                minimum_stock,
                product_id
            )

            cursor.execute(update_query, values)
            database.commit()

            print("Product updated successfully!")

        except ValueError:
            print("Please enter valid numeric values!")

        except mysql.connector.Error as error:
            if database:
                database.rollback()

            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database:
                database.close()


    def delete_product(self):

        database = None
        cursor = None

        try:
            product_id = input("Enter Product ID to delete: ")

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Check whether product exists
            query = """
                SELECT * FROM products
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))
            product = cursor.fetchone()

            if product is None:
                print("Product not found!")
                return

            # Display product details
            print("\nProduct Details:")
            print("ID:", product[0])
            print("Name:", product[1])
            print("Category:", product[2])
            print("Price:", product[3])
            print("Quantity:", product[4])

            # Ask for confirmation
            confirmation = input(
                "\nAre you sure you want to delete? (yes/no): "
            )

            if confirmation.lower() != "yes":
                print("Product deletion cancelled!")
                return

            # Delete product
            delete_query = """
                DELETE FROM products
                WHERE product_id = %s
            """

            cursor.execute(delete_query, (product_id,))

            database.commit()

            print("Product deleted successfully!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database:
                database.close()



