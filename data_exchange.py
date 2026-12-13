
import csv
from decimal import Decimal, InvalidOperation
from database import get_connection


class DataExchange:

    # 1. Import products from CSV into MySQL
    def import_products(self):

        file_path = input("Enter CSV file path: ").strip()

        try:
            with open(file_path, "r", newline="", encoding="utf-8-sig") as file:

                reader = csv.DictReader(file)

                required_columns = {
                    "product_id",
                    "product_name",
                    "category",
                    "price",
                    "quantity",
                    "minimum_stock"
                }

                if not reader.fieldnames or not required_columns.issubset(reader.fieldnames):
                    print("Invalid CSV format. Required columns are missing.")
                    return

                connection = get_connection()

                if connection is None:
                    return

                cursor = connection.cursor()

                imported = 0
                skipped = 0

                try:
                    for row in reader:

                        product_id = row["product_id"].strip()
                        product_name = row["product_name"].strip()
                        category = row["category"].strip()

                        try:
                            price = Decimal(row["price"])
                            quantity = int(row["quantity"])
                            minimum_stock = int(row["minimum_stock"])

                            if (
                                not product_id
                                or not product_name
                                or price <= 0
                                or quantity < 0
                                or minimum_stock < 0
                            ):
                                skipped += 1
                                continue

                        except (ValueError, InvalidOperation, TypeError):
                            skipped += 1
                            continue

                        # Check whether product ID already exists
                        cursor.execute(
                            "SELECT product_id FROM products WHERE product_id = %s",
                            (product_id,)
                        )

                        if cursor.fetchone():
                            skipped += 1
                            continue

                        cursor.execute(
                            """
                            INSERT INTO products
                            (product_id, product_name, category, price,
                             quantity, minimum_stock)
                            VALUES (%s, %s, %s, %s, %s, %s)
                            """,
                            (
                                product_id,
                                product_name,
                                category,
                                price,
                                quantity,
                                minimum_stock
                            )
                        )

                        imported += 1

                    connection.commit()

                    print("\nCSV import completed!")
                    print("Imported products:", imported)
                    print("Skipped rows:", skipped)

                except Exception as error:
                    connection.rollback()
                    print("Import failed:", error)

                finally:
                    cursor.close()
                    connection.close()

        except FileNotFoundError:
            print("CSV file not found.")

        except OSError as error:
            print("File error:", error)


    # 2. Export all products
    def export_products(self):

        file_path = input("Enter output CSV file name: ").strip()

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:
            cursor.execute("SELECT * FROM products")
            records = cursor.fetchall()

            columns = [column[0] for column in cursor.description]

            with open(file_path, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)
                writer.writerow(columns)
                writer.writerows(records)

            print("Products exported successfully!")

        except Exception as error:
            print("Export failed:", error)

        finally:
            cursor.close()
            connection.close()


    # 3. Export inventory report
    def export_inventory_report(self):

        file_path = input("Enter inventory report file name: ").strip()

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    product_id,
                    product_name,
                    category,
                    price,
                    quantity,
                    minimum_stock,
                    CASE
                        WHEN quantity <= minimum_stock THEN 'LOW STOCK'
                        ELSE 'AVAILABLE'
                    END AS stock_status
                FROM products
            """

            cursor.execute(query)
            records = cursor.fetchall()

            columns = [column[0] for column in cursor.description]

            with open(file_path, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)
                writer.writerow(columns)
                writer.writerows(records)

            print("Inventory report exported successfully!")

        except Exception as error:
            print("Export failed:", error)

        finally:
            cursor.close()
            connection.close()


    # 4. Export sales report
    def export_sales_report(self):

        file_path = input("Enter sales report file name: ").strip()

        connection = get_connection()

        if connection is None:
            return

        cursor = connection.cursor()

        try:
            query = """
                SELECT
                    o.order_id,
                    c.customer_name,
                    o.order_date,
                    oi.product_id,
                    p.product_name,
                    oi.quantity,
                    oi.unit_price,
                    oi.subtotal,
                    o.status
                FROM orders o
                JOIN customers c
                    ON o.customer_id = c.customer_id
                JOIN order_items oi
                    ON o.order_id = oi.order_id
                JOIN products p
                    ON oi.product_id = p.product_id
                WHERE o.status != 'Cancelled'
                ORDER BY o.order_date DESC
            """

            cursor.execute(query)
            records = cursor.fetchall()

            columns = [column[0] for column in cursor.description]

            with open(file_path, "w", newline="", encoding="utf-8") as file:

                writer = csv.writer(file)
                writer.writerow(columns)
                writer.writerows(records)

            print("Sales report exported successfully!")

        except Exception as error:
            print("Export failed:", error)

        finally:
            cursor.close()
            connection.close()


