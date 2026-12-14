
import csv
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

RAW_FILE = BASE_DIR / "data" / "raw" / "telecom_data.csv"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

OUTPUT_FILE = PROCESSED_DIR / "clean_telecom_data.csv"

seen_records = set()
cleaned_records = []
duplicate_count = 0
invalid_count = 0

# Read raw telecom data
with open(RAW_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        record_id = row["record_id"]

        # Remove duplicate records
        if record_id in seen_records:
            duplicate_count += 1
            continue

        seen_records.add(record_id)

        try:
            customer_id = int(row["customer_id"])
            call_duration = int(row["call_duration"])
            data_usage = float(row["data_usage"])
            sms_count = int(row["sms_count"])

            # Validate records
            if (
                customer_id <= 0
                or call_duration < 0
                or data_usage < 0
                or sms_count < 0
                or not row["region"].strip()
                or not row["timestamp"].strip()
            ):
                invalid_count += 1
                continue

            cleaned_records.append(row)

        except (ValueError, KeyError):
            invalid_count += 1

# Save cleaned records
if cleaned_records:
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=cleaned_records[0].keys()
        )
        writer.writeheader()
        writer.writerows(cleaned_records)

print("===================================")
print("TELECOM DATA CLEANING COMPLETED")
print("===================================")
print("Original unique IDs:", len(seen_records))
print("Duplicate records:", duplicate_count)
print("Invalid records:", invalid_count)
print("Clean records:", len(cleaned_records))
print("Output:", OUTPUT_FILE)
