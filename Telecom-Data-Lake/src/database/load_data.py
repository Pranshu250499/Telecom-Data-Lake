
import csv
from pathlib import Path
from src.database.db_connection import get_connection

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Prefer cleaned data; use raw data if cleaned file is unavailable
CLEAN_FILE = BASE_DIR / "data" / "processed" / "clean_telecom_data.csv"
RAW_FILE = BASE_DIR / "data" / "raw" / "telecom_data.csv"

INPUT_FILE = CLEAN_FILE if CLEAN_FILE.exists() else RAW_FILE


def load_telecom_data():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT_FILE}"
        )

    connection = get_connection()
    cursor = connection.cursor()

    query = """
        INSERT INTO telecom_records (
            record_id,
            customer_id,
            call_duration,
            data_usage,
            sms_count,
            region,
            record_timestamp
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (record_id) DO NOTHING
    """

    total_loaded = 0

    try:
        with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)
            batch = []

            for row in reader:

                batch.append((
                    int(row["record_id"]),
                    int(row["customer_id"]),
                    int(row["call_duration"]),
                    float(row["data_usage"]),
                    int(row["sms_count"]),
                    row["region"],
                    row["timestamp"]
                ))

                if len(batch) >= 1000:
                    cursor.executemany(query, batch)
                    total_loaded += cursor.rowcount
                    batch.clear()

            if batch:
                cursor.executemany(query, batch)
                total_loaded += cursor.rowcount

        connection.commit()

        print("================================")
        print("TELECOM DATA IMPORT SUCCESSFUL")
        print("================================")
        print("Dataset:", INPUT_FILE.name)
        print("New records inserted:", total_loaded)

    except Exception as error:
        connection.rollback()
        print("Data import failed:", error)
        raise

    finally:
        cursor.close()
        connection.close()


if __name__ == "__main__":
    load_telecom_data()
