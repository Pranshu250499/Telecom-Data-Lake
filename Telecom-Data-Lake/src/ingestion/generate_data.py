import csv
import random
from datetime import datetime, timedelta
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Output directory
OUTPUT_DIR = BASE_DIR / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Generate sample data
random.seed(42)

file_path = OUTPUT_DIR / "telecom_data.csv"

fields = [
    "record_id",
    "customer_id",
    "call_duration",
    "data_usage",
    "sms_count",
    "region",
    "timestamp"
]

with open(file_path, "w", newline="") as file:

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for i in range(10000):

        record = {
            "record_id": i + 1,
            "customer_id": random.randint(1000, 5000),
            "call_duration": random.randint(1, 1200),
            "data_usage": round(random.uniform(0.1, 500), 2),
            "sms_count": random.randint(0, 100),
            "region": random.choice([
                "Patna",
                "Delhi",
                "Mumbai",
                "Bangalore",
                "Kolkata"
            ]),
            "timestamp": datetime.now() - timedelta(
                days=random.randint(0, 30)
            )
        }

        writer.writerow(record)

print("================================")
print("TELECOM DATA GENERATION SUCCESS")
print("================================")
print("Total records: 10000")
print("File saved:", file_path)
