# Company XYZ – Marketing Analysis

## Project Structure

company-xyz-marketing-analysis/
│
├── database/
│   ├── setup_database.py
│   └── company_xyz.db
│
├── src/
│   ├── db_connection.py
│   ├── sql_solution.py
│   ├── pandas_solution.py
│   └── validator.py
│
├── output/
│
├── requirements.txt
└── README.md


## Setup

### 1. Create virtual environment (optional)

python -m venv venv
source venv/bin/activate        # Linux / Mac
venv\Scripts\activate           # Windows


### 2. Install dependencies

pip install -r requirements.txt


## Step 1 – Create Database

cd database
python setup_database.py

This creates:
database/company_xyz.db


## Step 2 – Run SQL Solution

From project root:

python src/sql_solution.py

Output:
output/output_sql.csv


## Step 3 – Run Pandas Solution

python src/pandas_solution.py

Output:
output/output_pandas.csv


## Step 4 – Validate Both Outputs

python src/validator.py

Expected:
Both solutions produce identical output.