import pandas as pd
from google.cloud import bigquery

def process_sales(event, context):

    file_name = event['name']
    bucket_name = event['bucket']

    file_path = f"gs://{bucket_name}/{file_name}"
    
    df = pd.read_csv(file_path)

    # 🔥 CLEAN COLUMN NAMES
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Now columns become:
    # transaction_id, date, customer_id, gender, age,
    # product_category, quantity, price_per_unit, total_amount

    # ✅ SELECT ONLY REQUIRED COLUMNS
    df = df[[
        'transaction_id',
        'date',
        'product_category',
        'quantity',
        'price_per_unit',
        'total_amount'
    ]]

    # Optional: ensure correct types
    df['quantity'] = df['quantity'].astype(int)
    df['price_per_unit'] = df['price_per_unit'].astype(float)
    df['total_amount'] = df['total_amount'].astype(float)

    # BigQuery
    client = bigquery.Client()
    table_id = "project-7c8b1e72-b1d9-4794-8e1.retail_dw.sales_final"

    job = client.load_table_from_dataframe(df, table_id)
    job.result()

    print("Data loaded successfully")