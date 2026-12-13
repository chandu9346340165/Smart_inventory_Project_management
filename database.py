import mysql.connector

def get_connection():

    try:
        connection = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "nanna.143",
            database = "smart_inventory"
        )

        if connection.is_connected():
            print("Database connected successfully !")

            return connection

    except mysql.connector.Error as error:
        print("Database connection failed", error)

        return None

if __name__ == "__main__":
    database = get_connection()

    if database:
        database.close()
        print("connection is closed.")

if __name__ == "__main__":
    database = get_connection()

    if database:
        cursor = database.cursor()
        cursor.execute("SELECT * FROM products")

        records = cursor.fetchall()

        for product in records:
            print(product)

        cursor.close()
        database.close()

