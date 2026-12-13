
from database import get_connection
import mysql.connector


class ReportsManager:

    # 1. TOTAL REVENUE
    def total_revenue(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    COALESCE(SUM(total_amount), 0),
                    COUNT(*)
                FROM orders
                WHERE status != 'Cancelled'
            """

            cursor.execute(query)

            result = cursor.fetchone()

            revenue = result[0]
            total_orders = result[1]

            print("\n===== TOTAL REVENUE REPORT =====")
            print("Total Revenue: Rs.", revenue)
            print("Total Orders:", total_orders)

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 2. DAILY SALES REPORT
    def daily_sales(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    COUNT(*),
                    COALESCE(SUM(total_amount), 0)
                FROM orders
                WHERE DATE(order_date) = CURDATE()
                AND status != 'Cancelled'
            """

            cursor.execute(query)

            result = cursor.fetchone()

            print("\n===== DAILY SALES REPORT =====")
            print("Date:", result_date if False else "Today")
            print("Total Orders:", result[0])
            print("Total Revenue: Rs.", result[1])

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 3. MONTHLY SALES REPORT
    def monthly_sales(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    COUNT(*),
                    COALESCE(SUM(total_amount), 0)
                FROM orders
                WHERE YEAR(order_date) = YEAR(CURDATE())
                AND MONTH(order_date) = MONTH(CURDATE())
                AND status != 'Cancelled'
            """

            cursor.execute(query)

            result = cursor.fetchone()

            print("\n===== MONTHLY SALES REPORT =====")
            print("Month:", "Current Month")
            print("Total Orders:", result[0])
            print("Total Revenue: Rs.", result[1])

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 4. BEST-SELLING PRODUCTS
    def best_selling_products(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    p.product_id,
                    p.product_name,
                    SUM(oi.quantity) AS total_sold,
                    SUM(oi.subtotal) AS total_sales
                FROM order_items oi
                JOIN products p
                ON oi.product_id = p.product_id
                JOIN orders o
                ON oi.order_id = o.order_id
                WHERE o.status != 'Cancelled'
                GROUP BY p.product_id, p.product_name
                ORDER BY total_sold DESC
                LIMIT 10
            """

            cursor.execute(query)

            records = cursor.fetchall()

            print("\n===== BEST-SELLING PRODUCTS =====")

            if not records:
                print("No sales records available!")
                return

            for product in records:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Quantity Sold:", product[2])
                print("Total Sales: Rs.", product[3])

                print("-------------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 5. ORDER SUMMARY
    def order_summary(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT status, COUNT(*)
                FROM orders
                GROUP BY status
            """

            cursor.execute(query)

            records = cursor.fetchall()

            print("\n===== ORDER SUMMARY =====")

            if not records:
                print("No orders available!")
                return

            total_orders = 0

            for record in records:

                print(record[0], ":", record[1])
                total_orders += record[1]

            print("-------------------------")
            print("Total Orders:", total_orders)

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()


    # 6. LOW STOCK REPORT
    def low_stock_report(self):

        database = None
        cursor = None

        try:
            database = get_connection()

            if database is None:
                return

            cursor = database.cursor()

            query = """
                SELECT
                    product_id,
                    product_name,
                    quantity,
                    minimum_stock
                FROM products
                WHERE quantity <= minimum_stock
                ORDER BY quantity ASC
            """

            cursor.execute(query)

            records = cursor.fetchall()

            print("\n===== LOW STOCK REPORT =====")

            if not records:
                print("All products have sufficient stock!")
                return

            for product in records:

                print("\nProduct ID:", product[0])
                print("Product Name:", product[1])
                print("Available Stock:", product[2])
                print("Minimum Stock:", product[3])
                print("Status: Restock Required")

                print("-----------------------------")

        except mysql.connector.Error as error:
            print("Database error:", error)

        finally:
            if cursor:
                cursor.close()

            if database and database.is_connected():
                database.close()



