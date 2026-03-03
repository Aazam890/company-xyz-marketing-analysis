import sqlite3
import os

DB_PATH = "company_xyz.db"

def create_connection():
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.execute("PRAGMA foreign_keys = ON;")  # Enable FK enforcement
        return conn
    except sqlite3.Error as e:
        raise Exception(f"Connection failed: {e}")


def create_tables(conn):
    try:
        cursor = conn.cursor()

        # Drop tables if exist (for re-testing)
        cursor.executescript("""
        DROP TABLE IF EXISTS Orders;
        DROP TABLE IF EXISTS Sales;
        DROP TABLE IF EXISTS Items;
        DROP TABLE IF EXISTS Customer;
        """)

        # Create Customer table
        cursor.execute("""
        CREATE TABLE Customer (
            customer_id INTEGER PRIMARY KEY,
            age INTEGER NOT NULL
        );
        """)

        # Create Sales table
        cursor.execute("""
        CREATE TABLE Sales (
            sales_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES Customer(customer_id)
        );
        """)

        # Create Items table
        cursor.execute("""
        CREATE TABLE Items (
            item_id INTEGER PRIMARY KEY,
            item_name TEXT NOT NULL
        );
        """)

        # Create Orders table
        cursor.execute("""
        CREATE TABLE Orders (
            order_id INTEGER PRIMARY KEY,
            sales_id INTEGER NOT NULL,
            item_id INTEGER NOT NULL,
            quantity INTEGER,
            FOREIGN KEY (sales_id) REFERENCES Sales(sales_id),
            FOREIGN KEY (item_id) REFERENCES Items(item_id)
        );
        """)

        conn.commit()
        print("✅ Tables created successfully")

    except Exception as e:
        raise Exception(f"Table creation failed: {e}")


def insert_test_data(conn):
    try:
        cursor = conn.cursor()

        # Insert Customers (only some within 18–35)
        customers = [
            (1, 21),
            (2, 23),
            (3, 35),
            (4, 40)  # should be excluded (age > 35)
        ]
        cursor.executemany("INSERT INTO Customer VALUES (?, ?);", customers)

        # Insert Items
        items = [
            (1, 'x'),
            (2, 'y'),
            (3, 'z')
        ]
        cursor.executemany("INSERT INTO Items VALUES (?, ?);", items)

        # Insert Sales
        sales = [
            (1, 1),
            (2, 1),
            (3, 2),
            (4, 3),
            (5, 4)
        ]
        cursor.executemany("INSERT INTO Sales VALUES (?, ?);", sales)

        # Insert Orders
        # Customer 1 → total X = 10
        orders = [
            (1, 1, 1, 5),     # sales_id 1, item x
            (2, 2, 1, 5),     # sales_id 2, item x

            # Customer 2 → one of each
            (3, 3, 1, 1),
            (4, 3, 2, 1),
            (5, 3, 3, 1),

            # Customer 3 → total Z = 2
            (6, 4, 3, 1),
            (7, 4, 3, 1),

            # NULL quantities (should be ignored)
            (8, 1, 2, None),
            (9, 2, 3, None),

            # Customer 4 (age 40 → excluded)
            (10, 5, 1, 10)
        ]
        cursor.executemany("INSERT INTO Orders VALUES (?, ?, ?, ?);", orders)

        conn.commit()
        print("✅ Test data inserted successfully")

    except Exception as e:
        raise Exception(f"Data insertion failed: {e}")


def main():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)

    conn = create_connection()
    create_tables(conn)
    insert_test_data(conn)
    conn.close()
    print("🎯 Database setup complete!")


if __name__ == "__main__":
    main()