import os
import pandas as pd
from db_connection import get_connection
from query import PANDAS_BASE_QUERY


def fetch_data_pandas(db_path):
    try:
        conn = get_connection(db_path)
        df = pd.read_sql_query(PANDAS_BASE_QUERY, conn)
        return df
    except Exception as e:
        raise Exception(f"Pandas query failed: {e}")
    finally:
        conn.close()

def transform_data(df):
    # Exclude NULL (important requirement)
    df = df[df["quantity"].notna()]

    result = (
        df.groupby(["customer_id", "age", "item_name"])["quantity"]
        .sum()
        .reset_index()
    )

    result = result[result["quantity"] > 0]

    result["quantity"] = result["quantity"].astype(int)

    result.columns = ["Customer", "Age", "Item", "Quantity"]

    return result.sort_values(by="Customer")

def export_to_csv(df, output_file):
    try:
        df.to_csv(output_file, sep=";", index=False)
    except Exception as e:
        raise Exception(f"CSV export failed: {e}")

def run_pandas_solution(db_path, output_file):
    df = fetch_data_pandas(db_path)
    result = transform_data(df)
    export_to_csv(result, output_file)

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    db_path = os.path.join(BASE_DIR, "database", "company_xyz.db")
    output_path = os.path.join(BASE_DIR, "output", "output_pandas.csv")
    run_pandas_solution(db_path, output_path)
    print("🎯 CSV Generated Successfully!")