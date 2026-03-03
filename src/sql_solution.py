import os
import csv
from db_connection import get_connection

QUERY = """
SELECT 
    c.customer_id AS Customer,
    c.age AS Age,
    i.item_name AS Item,
    SUM(o.quantity) AS Quantity
FROM Customer c
JOIN Sales s ON c.customer_id = s.customer_id
JOIN Orders o ON s.sales_id = o.sales_id
JOIN Items i ON o.item_id = i.item_id
WHERE 
    c.age BETWEEN 18 AND 35
    AND o.quantity IS NOT NULL
GROUP BY c.customer_id, c.age, i.item_name
HAVING SUM(o.quantity) > 0
ORDER BY c.customer_id;
"""

def fetch_data_sql(db_path):
    conn = None
    try:
        conn = get_connection(db_path)
        cursor = conn.cursor()
        cursor.execute(QUERY)
        rows = cursor.fetchall()
        return rows
    except Exception as e:
        raise Exception(f"SQL query failed: {e}")
    finally:
        if conn is not None:
            conn.close()

def export_to_csv(data, output_file):
    try:
        with open(output_file, "w", newline="") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(["Customer", "Age", "Item", "Quantity"])
            writer.writerows(data)
    except Exception as e:
        raise Exception(f"CSV export failed: {e}")

def run_sql_solution(db_path, output_file):
    data = fetch_data_sql(db_path)
    export_to_csv(data, output_file)

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    db_path = os.path.join(BASE_DIR, "database", "company_xyz.db")
    output_path = os.path.join(BASE_DIR, "output", "output_sql.csv")

    run_sql_solution(db_path,output_path)

    