from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import count, sum, avg, desc

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_DIR = BASE_DIR / "data" / "spark_processed" / "telecom_records"
REPORT_DIR = BASE_DIR / "reports" / "spark"


def generate_reports():

    spark = (
        SparkSession.builder
        .appName("TelecomSparkReports")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        df = spark.read.parquet(str(INPUT_DIR))

        # Regional usage report
        region_report = (
            df.groupBy("region")
            .agg(
                count("*").alias("total_records"),
                sum("data_usage").alias("total_data_usage"),
                avg("data_usage").alias("average_data_usage")
            )
            .orderBy(desc("total_data_usage"))
        )

        region_report.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(str(REPORT_DIR / "region_usage"))

        # Customer usage report
        customer_report = (
            df.groupBy("customer_id")
            .agg(
                count("*").alias("total_calls"),
                sum("data_usage").alias("total_data_usage"),
                avg("data_usage").alias("average_data_usage")
            )
            .orderBy(desc("total_data_usage"))
        )

        customer_report.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(str(REPORT_DIR / "customer_usage"))

        # Top 10 customers report
        top_customers = customer_report.limit(10)

        top_customers.coalesce(1).write.mode("overwrite").option(
            "header", True
        ).csv(str(REPORT_DIR / "top_10_customers"))

        print("\nSPARK REPORTS GENERATED SUCCESSFULLY!")
        print("Report location:", REPORT_DIR)

    finally:
        spark.stop()


if __name__ == "__main__":
    generate_reports()
