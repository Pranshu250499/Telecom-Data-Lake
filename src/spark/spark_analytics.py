
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import (
    count,
    countDistinct,
    sum,
    avg,
    desc
)

BASE_DIR = Path(__file__).resolve().parents[2]
INPUT_DIR = BASE_DIR / "data" / "spark_processed" / "telecom_records"


def run_analytics():
    spark = (
        SparkSession.builder
        .appName("TelecomSparkAnalytics")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        df = spark.read.parquet(str(INPUT_DIR))

        print("\n===== OVERALL TELECOM STATISTICS =====")

        df.select(
            count("*").alias("total_records"),
            countDistinct("customer_id").alias("total_customers"),
            avg("call_duration").alias("avg_call_duration"),
            avg("data_usage").alias("avg_data_usage")
        ).show(truncate=False)

        print("\n===== REGION-WISE ANALYTICS =====")

        region_stats = (
            df.groupBy("region")
            .agg(
                count("*").alias("total_records"),
                sum("data_usage").alias("total_data_usage"),
                avg("data_usage").alias("avg_data_usage")
            )
            .orderBy(desc("total_data_usage"))
        )

        region_stats.show(truncate=False)

        print("\n===== TOP 10 CUSTOMERS =====")

        customer_stats = (
            df.groupBy("customer_id")
            .agg(
                sum("data_usage").alias("total_data_usage"),
                count("*").alias("total_calls")
            )
            .orderBy(desc("total_data_usage"))
        )

        customer_stats.show(10, truncate=False)

        print("\nSpark Analytics Completed Successfully!")

    finally:
        spark.stop()


if __name__ == "__main__":
    run_analytics()
