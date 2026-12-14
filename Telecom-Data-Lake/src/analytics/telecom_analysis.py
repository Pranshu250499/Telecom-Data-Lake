import csv
from collections import defaultdict
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "clean_telecom_data.csv"
REPORT_DIR = BASE_DIR / "reports"

REPORT_DIR.mkdir(parents=True, exist_ok=True)

customer_stats = defaultdict(lambda: {
    "total_data_usage": 0.0,
    "total_calls": 0,
    "total_call_duration": 0,
    "total_sms": 0
})

region_stats = defaultdict(float)

# Read cleaned data
with open(INPUT_FILE, "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        customer = row["customer_id"]
        region = row["region"]

        usage = float(row["data_usage"])
        duration = int(row["call_duration"])
        sms = int(row["sms_count"])

        customer_stats[customer]["total_data_usage"] += usage
        customer_stats[customer]["total_calls"] += 1
        customer_stats[customer]["total_call_duration"] += duration
        customer_stats[customer]["total_sms"] += sms

        region_stats[region] += usage

# Export customer analytics
customer_file = REPORT_DIR / "customer_usage.csv"

with open(customer_file, "w", newline="", encoding="utf-8") as file:
    fields = [
        "customer_id",
        "total_data_usage",
        "total_calls",
        "total_call_duration",
        "total_sms"
    ]

    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()

    for customer, stats in customer_stats.items():
        writer.writerow({
            "customer_id": customer,
            **stats
        })

# Export regional analytics
region_file = REPORT_DIR / "region_usage.csv"

with open(region_file, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["region", "total_data_usage"])

    for region, usage in sorted(region_stats.items()):
        writer.writerow([region, round(usage, 2)])

# Display top 10 customers
top_customers = sorted(
    customer_stats.items(),
    key=lambda item: item[1]["total_data_usage"],
    reverse=True
)[:10]

print("===================================")
print("TELECOM ANALYTICS COMPLETED")
print("===================================")

print("\nTOP 10 CUSTOMERS BY DATA USAGE")

for customer, stats in top_customers:
    print(
        customer,
        round(stats["total_data_usage"], 2),
        "GB"
    )

print("\nREGION-WISE DATA USAGE")

for region, usage in sorted(region_stats.items()):
    print(region, round(usage, 2), "GB")

print("\nReports saved successfully!")
