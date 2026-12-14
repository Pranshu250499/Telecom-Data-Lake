
import csv
import unittest
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = BASE_DIR / "data/raw/telecom_data.csv"
CLEAN_FILE = BASE_DIR / "data/processed/clean_telecom_data.csv"

CUSTOMER_REPORT = BASE_DIR / "reports/customer_usage.csv"
REGION_REPORT = BASE_DIR / "reports/region_usage.csv"

DASHBOARD = BASE_DIR / "reports/telecom_dashboard.html"


class TelecomPipelineTests(unittest.TestCase):

    def test_raw_file_exists(self):
        self.assertTrue(RAW_FILE.exists())

    def test_raw_record_count(self):
        with open(RAW_FILE, newline="", encoding="utf-8") as file:
            records = list(csv.DictReader(file))

        self.assertEqual(len(records), 10000)

    def test_required_columns(self):
        with open(RAW_FILE, newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            required = {
                "record_id",
                "customer_id",
                "call_duration",
                "data_usage",
                "sms_count",
                "region",
                "timestamp"
            }

            self.assertTrue(required.issubset(reader.fieldnames))

    def test_clean_file_exists(self):
        self.assertTrue(CLEAN_FILE.exists())

    def test_clean_data_validity(self):
        with open(CLEAN_FILE, newline="", encoding="utf-8") as file:
            records = list(csv.DictReader(file))

        self.assertGreater(len(records), 0)

        record_ids = set()

        for row in records:
            self.assertGreater(int(row["customer_id"]), 0)
            self.assertGreaterEqual(int(row["call_duration"]), 0)
            self.assertGreaterEqual(float(row["data_usage"]), 0)
            self.assertGreaterEqual(int(row["sms_count"]), 0)

            self.assertNotIn(row["record_id"], record_ids)
            record_ids.add(row["record_id"])

    def test_customer_report_exists(self):
        self.assertTrue(CUSTOMER_REPORT.exists())

    def test_region_report_exists(self):
        self.assertTrue(REGION_REPORT.exists())

    def test_dashboard_exists(self):
        self.assertTrue(DASHBOARD.exists())

    def test_dashboard_content(self):
        html = DASHBOARD.read_text(encoding="utf-8")

        self.assertIn("Telecom Data Lake Dashboard", html)
        self.assertIn("Regional Internet Usage Analysis", html)


if __name__ == "__main__":
    unittest.main(verbosity=2)
