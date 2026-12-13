
from product import ProductManager
from supplier import SupplierManager
from customer import CustomerManager
from inventory import InventoryManager
from order import OrderManager
from reports import ReportsManager
from data_exchange import DataExchange


# Create objects
product = ProductManager()
supplier = SupplierManager()
customer = CustomerManager()
inventory = InventoryManager()
order = OrderManager()
report = ReportsManager()
exchange = DataExchange()


# Product menu
def product_menu():

    while True:
        print("\n===== PRODUCT MANAGEMENT =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            product.add_product()

        elif choice == "2":
            product.view_products()

        elif choice == "3":
            product.search_product()

        elif choice == "4":
            product.update_product()

        elif choice == "5":
            product.delete_product()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Supplier menu
def supplier_menu():

    while True:
        print("\n===== SUPPLIER MANAGEMENT =====")
        print("1. Add Supplier")
        print("2. View Suppliers")
        print("3. Search Supplier")
        print("4. Update Supplier")
        print("5. Delete Supplier")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            supplier.add_supplier()

        elif choice == "2":
            supplier.view_suppliers()

        elif choice == "3":
            supplier.search_supplier()

        elif choice == "4":
            supplier.update_supplier()

        elif choice == "5":
            supplier.delete_supplier()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Customer menu
def customer_menu():

    while True:
        print("\n===== CUSTOMER MANAGEMENT =====")
        print("1. Add Customer")
        print("2. View Customers")
        print("3. Search Customer")
        print("4. Update Customer")
        print("5. Delete Customer")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            customer.add_customer()

        elif choice == "2":
            customer.view_customers()

        elif choice == "3":
            customer.search_customer()

        elif choice == "4":
            customer.update_customer()

        elif choice == "5":
            customer.delete_customer()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Inventory menu
def inventory_menu():

    while True:
        print("\n===== INVENTORY MANAGEMENT =====")
        print("1. Stock In")
        print("2. Stock Out")
        print("3. Check Stock")
        print("4. Low Stock Alert")
        print("5. Stock History")
        print("6. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            inventory.stock_in()

        elif choice == "2":
            inventory.stock_out()

        elif choice == "3":
            inventory.check_stock()

        elif choice == "4":
            inventory.low_stock_alert()

        elif choice == "5":
            inventory.stock_history()

        elif choice == "6":
            break

        else:
            print("Invalid choice!")


# Order menu
def order_menu():

    while True:
        print("\n===== ORDER MANAGEMENT =====")
        print("1. Create Order")
        print("2. View Orders")
        print("3. View Order Details")
        print("4. Cancel Order")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            order.create_order()

        elif choice == "2":
            order.view_orders()

        elif choice == "3":
            order.view_order_details()

        elif choice == "4":
            order.cancel_order()

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# Reports menu
def reports_menu():

    while True:
        print("\n===== REPORTS =====")
        print("1. Total Revenue")
        print("2. Daily Sales")
        print("3. Monthly Sales")
        print("4. Best Selling Products")
        print("5. Order Summary")
        print("6. Low Stock Report")
        print("7. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            report.total_revenue()

        elif choice == "2":
            report.daily_sales()

        elif choice == "3":
            report.monthly_sales()

        elif choice == "4":
            report.best_selling_products()

        elif choice == "5":
            report.order_summary()

        elif choice == "6":
            report.low_stock_report()

        elif choice == "7":
            break

        else:
            print("Invalid choice!")


# CSV menu
def csv_menu():

    while True:
        print("\n===== CSV IMPORT / EXPORT =====")
        print("1. Import Products")
        print("2. Export Products")
        print("3. Export Inventory Report")
        print("4. Export Sales Report")
        print("5. Back")

        choice = input("Enter choice: ")

        if choice == "1":
            exchange.import_products()

        elif choice == "2":
            exchange.export_products()

        elif choice == "3":
            exchange.export_inventory_report()

        elif choice == "4":
            exchange.export_sales_report()

        elif choice == "5":
            break

        else:
            print("Invalid choice!")


# Main application
def main():

    while True:

        print("\n====================================")
        print("   SMART INVENTORY MANAGEMENT SYSTEM")
        print("====================================")

        print("1. Product Management")
        print("2. Supplier Management")
        print("3. Customer Management")
        print("4. Inventory Management")
        print("5. Order Management")
        print("6. Reports")
        print("7. CSV Import / Export")
        print("8. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            product_menu()

        elif choice == "2":
            supplier_menu()

        elif choice == "3":
            customer_menu()

        elif choice == "4":
            inventory_menu()

        elif choice == "5":
            order_menu()

        elif choice == "6":
            reports_menu()

        elif choice == "7":
            csv_menu()

        elif choice == "8":
            print("Thank you for using Smart Inventory System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
