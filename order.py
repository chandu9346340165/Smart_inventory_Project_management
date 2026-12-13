
from database import get_connection
import mysql.connector
from decimal import Decimal, InvalidOperation


class OrderManager:

    # 1. CREATE ORDER
    def create_order(self):

        database = None
        cursor = None

        try:
            print("\n========== CREATE ORDER ==========")

            customer_id = input("Enter Customer ID: ").strip()

            if not customer_id:
                print("Customer ID is required!")
                return

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Start database transaction
            database.start_transaction()

            # Verify customer
            cursor.execute(
                """
                SELECT customer_name
                FROM customers
                WHERE customer_id = %s
                """,
                (customer_id,)
            )

            customer = cursor.fetchone()

            if customer is None:
                database.rollback()
                print("Customer not found!")
                return

            print("Customer:", customer[0])

            # Create order
            cursor.execute(
                """
                INSERT INTO orders
                (customer_id, total_amount, status)
                VALUES (%s, %s, %s)
                """,
                (customer_id, Decimal("0.00"), "Confirmed")
            )

            order_id = cursor.lastrowid

            total_amount = Decimal("0.00")

            while True:

                print("\nEnter product details")

                product_id = input(
                    "Enter Product ID: "
                ).strip()

                if not product_id:
                    print("Product ID is required!")
                    raise ValueError("Invalid product ID")

                quantity = int(
                    input("Enter Quantity: ")
                )

                if quantity <= 0:
                    raise ValueError("Quantity must be positive")

                # Lock product row to prevent
                # simultaneous overselling
                cursor.execute(
                    """
                    SELECT product_name, price, quantity
                    FROM products
                    WHERE product_id = %s
                    FOR UPDATE
                    """,
                    (product_id,)
                )

                product = cursor.fetchone()

                if product is None:
                    raise ValueError("Product not found!")

                product_name = product[0]
                unit_price = Decimal(str(product[1]))
                available_stock = product[2]

                # Check available stock
                if quantity > available_stock:
                    raise ValueError(
                        f"Insufficient stock for {product_name}. "
                        f"Available: {available_stock}"
                    )

                subtotal = unit_price * quantity

                # Insert order item
                cursor.execute(
                    """
                    INSERT INTO order_items
                    (order_id, product_id, quantity,
                     unit_price, subtotal)
                    VALUES (%s, %s, %s, %s, %s)
                    """,
                    (
                        order_id,
                        product_id,
                        quantity,
                        unit_price,
                        subtotal
                    )
                )

                # Reduce inventory
                cursor.execute(
                    """
                    UPDATE products
                    SET quantity = quantity - %s
                    WHERE product_id = %s
                    AND quantity >= %s
                    """,
                    (quantity, product_id, quantity)
                )

                if cursor.rowcount != 1:
                    raise ValueError("Stock update failed!")

                # Record stock movement
                cursor.execute(
                    """
                    INSERT INTO stock_movements
                    (product_id, movement_type, quantity)
                    VALUES (%s, 'OUT', %s)
                    """,
                    (product_id, quantity)
                )

                total_amount += subtotal

                print("\nProduct added to order!")
                print("Product:", product_name)
                print("Subtotal:", subtotal)

                another = input(
                    "\nAdd another product? (yes/no): "
                ).strip().lower()

                if another != "yes":
                    break

            # Update total order amount
            cursor.execute(
                """
                UPDATE orders
                SET total_amount = %s
                WHERE order_id = %s
                """,
                (total_amount, order_id)
            )

            # Save everything together
            database.commit()

            print("\n========== ORDER SUCCESS ==========")
            print("Order ID:", order_id)
            print("Customer:", customer[0])
            print("Total Amount: Rs.", total_amount)
            print("Status: Confirmed")
            print("Order created successfully!")

        except (ValueError, InvalidOperation) as error:

            if database:
                database.rollback()

            print("Order failed:", error)
            print("No order or stock changes were saved.")

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)
            print("Order transaction rolled back.")

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 2. VIEW ALL ORDERS
    def view_orders(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    o.order_id,
                    o.customer_id,
                    c.customer_name,
                    o.order_date,
                    o.total_amount,
                    o.status
                FROM orders o
                JOIN customers c
                ON o.customer_id = c.customer_id
                ORDER BY o.order_id DESC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            if not records:
                print("No orders available!")
                return

            print("\n========== ORDER LIST ==========")

            for order in records:

                print("\nOrder ID:", order[0])
                print("Customer ID:", order[1])
                print("Customer Name:", order[2])
                print("Order Date:", order[3])
                print("Total Amount: Rs.", order[4])
                print("Status:", order[5])

                print("--------------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 3. VIEW ORDER DETAILS
    def view_order_details(self):

        database = None
        cursor = None

        try:
            order_id = int(input("Enter Order ID: "))

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            # Get order information
            cursor.execute(
                """
                SELECT o.order_id, c.customer_name,
                       o.order_date, o.total_amount, o.status
                FROM orders o
                JOIN customers c
                ON o.customer_id = c.customer_id
                WHERE o.order_id = %s
                """,
                (order_id,)
            )

            order = cursor.fetchone()

            if order is None:
                print("Order not found!")
                return

            print("\n========== ORDER DETAILS ==========")
            print("Order ID:", order[0])
            print("Customer:", order[1])
            print("Date:", order[2])
            print("Total Amount: Rs.", order[3])
            print("Status:", order[4])

            # Get individual order items
            cursor.execute(
                """
                SELECT
                    oi.product_id,
                    p.product_name,
                    oi.quantity,
                    oi.unit_price,
                    oi.subtotal
                FROM order_items oi
                JOIN products p
                ON oi.product_id = p.product_id
                WHERE oi.order_id = %s
                """,
                (order_id,)
            )

            items = cursor.fetchall()

            print("\n---------- ORDER ITEMS ----------")

            for item in items:

                print("\nProduct ID:", item[0])
                print("Product:", item[1])
                print("Quantity:", item[2])
                print("Unit Price:", item[3])
                print("Subtotal:", item[4])

            print("---------------------------------")

        except ValueError:
            print("Please enter a valid Order ID!")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 4. CANCEL ORDER
    def cancel_order(self):

        database = None
        cursor = None

        try:
            order_id = int(input("Enter Order ID to cancel: "))

            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            database.start_transaction()

            # Lock order record
            cursor.execute(
                """
                SELECT status
                FROM orders
                WHERE order_id = %s
                FOR UPDATE
                """,
                (order_id,)
            )

            order = cursor.fetchone()

            if order is None:
                database.rollback()
                print("Order not found!")
                return

            if order[0] == "Cancelled":
                database.rollback()
                print("This order is already cancelled!")
                return

            confirmation = input(
                "Are you sure you want to cancel? (yes/no): "
            ).strip().lower()

            if confirmation != "yes":
                database.rollback()
                print("Order cancellation stopped!")
                return

            # Retrieve ordered products
            cursor.execute(
                """
                SELECT product_id, quantity
                FROM order_items
                WHERE order_id = %s
                """,
                (order_id,)
            )

            items = cursor.fetchall()

            # Restore stock
            for item in items:

                product_id = item[0]
                quantity = item[1]

                cursor.execute(
                    """
                    UPDATE products
                    SET quantity = quantity + %s
                    WHERE product_id = %s
                    """,
                    (quantity, product_id)
                )

                if cursor.rowcount != 1:
                    raise ValueError(
                        "Could not restore product stock!"
                    )

                # Record stock returned
                cursor.execute(
                    """
                    INSERT INTO stock_movements
                    (product_id, movement_type, quantity)
                    VALUES (%s, 'IN', %s)
                    """,
                    (product_id, quantity)
                )

            # Update order status
            cursor.execute(
                """
                UPDATE orders
                SET status = 'Cancelled'
                WHERE order_id = %s
                """,
                (order_id,)
            )

            database.commit()

            print("Order cancelled successfully!")
            print("Inventory stock restored.")

        except (ValueError, InvalidOperation) as error:

            if database:
                database.rollback()

            print("Cancellation failed:", error)

        except mysql.connector.Error as error:

            if database:
                database.rollback()

            print("Database error:", error)

        finally:

            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


