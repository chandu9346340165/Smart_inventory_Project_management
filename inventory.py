
from database import get_connection
import mysql.connector


class InventoryManager:

    # 1. STOCK IN
    def stock_in(self):

        database = None
        cursor = None

        try:
            print("\n===== STOCK IN =====")

            product_id = input("Enter Product ID: ").strip()
            quantity = int(input("Enter Received Quantity: "))

            if not product_id or quantity <= 0:
                print("Invalid product ID or quantity!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Check whether product exists
            query = """
                SELECT product_id, product_name
                FROM products
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))
            product = cursor.fetchone()

            if product is None:
                print("Product not found!")
                return

            # Increase stock
            update_query = """
                UPDATE products
                SET quantity = quantity + %s
                WHERE product_id = %s
            """

            cursor.execute(
                update_query,
                (quantity, product_id)
            )

            # Record stock movement
            movement_query = """
                INSERT INTO stock_movements
                (product_id, movement_type, quantity)
                VALUES (%s, 'IN', %s)
            """

            cursor.execute(
                movement_query,
                (product_id, quantity)
            )

            database.commit()

            print("Stock added successfully!")
            print("Product:", product[1])
            print("Quantity Added:", quantity)

        except ValueError:
            print("Please enter a valid quantity!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 2. STOCK OUT
    def stock_out(self):

        database = None
        cursor = None

        try:
            print("\n===== STOCK OUT =====")

            product_id = input("Enter Product ID: ").strip()
            quantity = int(input("Enter Sold Quantity: "))

            if not product_id or quantity <= 0:
                print("Invalid product ID or quantity!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Check available stock
            query = """
                SELECT product_name, quantity
                FROM products
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))
            product = cursor.fetchone()

            if product is None:
                print("Product not found!")
                return

            product_name = product[0]
            available_stock = product[1]

            if quantity > available_stock:
                print("Insufficient stock!")
                print("Available Stock:", available_stock)
                return

            # Reduce stock safely
            update_query = """
                UPDATE products
                SET quantity = quantity - %s
                WHERE product_id = %s
                AND quantity >= %s
            """

            cursor.execute(
                update_query,
                (quantity, product_id, quantity)
            )

            if cursor.rowcount == 0:
                print("Stock update failed. Please retry.")
                database.rollback()
                return

            # Record stock movement
            movement_query = """
                INSERT INTO stock_movements
                (product_id, movement_type, quantity)
                VALUES (%s, 'OUT', %s)
            """

            cursor.execute(
                movement_query,
                (product_id, quantity)
            )

            database.commit()

            print("Stock reduced successfully!")
            print("Product:", product_name)
            print("Quantity Sold:", quantity)
            print("Remaining Stock:", available_stock - quantity)

        except ValueError:
            print("Please enter a valid quantity!")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 3. CHECK STOCK
    def check_stock(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            product_id = input(
                "Enter Product ID: "
            ).strip()

            query = """
                SELECT product_id, product_name,
                       quantity, minimum_stock
                FROM products
                WHERE product_id = %s
            """

            cursor.execute(query, (product_id,))

            product = cursor.fetchone()

            if product:

                print("\n===== STOCK DETAILS =====")

                print("Product ID:", product[0])
                print("Product Name:", product[1])
                print("Available Stock:", product[2])
                print("Minimum Stock:", product[3])

                if product[2] <= product[3]:
                    print("ALERT: Low stock!")
                else:
                    print("Stock status: Normal")

            else:
                print("Product not found!")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 4. LOW STOCK ALERT
    def low_stock_alert(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT product_id, product_name,
                       quantity, minimum_stock
                FROM products
                WHERE quantity <= minimum_stock
                ORDER BY quantity ASC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            print("\n===== LOW STOCK ALERT =====")

            if not records:
                print("All products have sufficient stock!")
                return

            for product in records:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Available Quantity:", product[2])
                print("Minimum Stock:", product[3])
                print("Status: LOW STOCK")

                print("---------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 5. STOCK MOVEMENT HISTORY
    def stock_history(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            product_id = input(
                "Enter Product ID (leave blank for all): "
            ).strip()

            if product_id:

                query = """
                    SELECT movement_id, product_id,
                           movement_type, quantity,
                           movement_date
                    FROM stock_movements
                    WHERE product_id = %s
                    ORDER BY movement_date DESC
                """

                cursor.execute(query, (product_id,))

            else:

                query = """
                    SELECT movement_id, product_id,
                           movement_type, quantity,
                           movement_date
                    FROM stock_movements
                    ORDER BY movement_date DESC
                """

                cursor.execute(query)

            records = cursor.fetchall()

            if not records:
                print("No stock movement history found!")
                return

            print("\n========== STOCK HISTORY ==========")

            for movement in records:

                print("\nMovement ID:", movement[0])
                print("Product ID:", movement[1])
                print("Movement Type:", movement[2])
                print("Quantity:", movement[3])
                print("Date:", movement[4])

                print("-----------------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()



