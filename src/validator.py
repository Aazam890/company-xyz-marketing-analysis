import os
import pandas as pd

def validate_outputs(file1, file2):
    df1 = pd.read_csv(file1, sep=";")
    df2 = pd.read_csv(file2, sep=";")

    if df1.equals(df2):
        print("✅ Both solutions produce identical output.")
    else:
        print("❌ Outputs differ!")

if __name__ == "__main__":

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    sql_output_path = os.path.join(BASE_DIR, "output", "output_pandas.csv")
    pandas_output_path = os.path.join(BASE_DIR, "output", "output_sql.csv")

    validate_outputs(
        sql_output_path,
        pandas_output_path
    )