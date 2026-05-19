import psycopg2
import pandas as pd
from datetime import datetime

DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "data_analysis_db",
    "user": "postgres",
    "password": "postgres"
}

TABLE_NAME = "pallet_report"

today = datetime.now().strftime("%Y%m%d")
OUTPUT_FILE = f"pallet_report_{today}.csv"


def export_table():
    try:
        conn = psycopg2.connect(**DB_CONFIG)

        query = f"SELECT * FROM {TABLE_NAME}"
        df = pd.read_sql(query, conn)

        df.to_csv(OUTPUT_FILE, index=False, encoding="utf-8")

        print(f"✅ Export completed: {OUTPUT_FILE}")

    except Exception as e:
        print("❌ Error:", e)

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    export_table()