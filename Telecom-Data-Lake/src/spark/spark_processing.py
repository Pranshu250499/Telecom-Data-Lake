from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

BASE_DIR = Path(__file__).resolve().parents[2]

CLEAN_FILE = BASE_DIR / "data" / "processed" / "clean_telecom_data.csv"
RAW_FILE = BASE_DIR / "data" / "raw" / "telecom_data.csv"

INPUT_FILE = CLEAN_FILE if CLEAN_FILE.exists() else RAW_FILE

OUTPUT_DIR = BASE_DIR / "data" / "spark_processed" / "telecom_records"


def process_telecom_data():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(f"Dataset not found: {INPUT_FILE}")

    spark = (
        SparkSession.builder
        .appName("TelecomDataProcessing")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        print("Reading dataset:", INPUT_FILE)

        df = spark.read.csv(
            str(INPUT_FILE),
            header=True,
            inferSchema=True
        )

        print("Original records:", df.count())

        df = df.dropDuplicates(["record_id"])

        df = df.dropna(
            subset=["record_id", "customer_id", "region"]
        )

        df = (
            df.withColumn("call_duration", col("call_duration").cast("integer"))
              .withColumn("data_usage", col("data_usage").cast("double"))
              .withColumn("sms_count", col("sms_count").cast("integer"))
        )

        print("Cleaned records:", df.count())

        df.write.mode("overwrite").parquet(str(OUTPUT_DIR))

        print("Spark Processing Completed!")
        print("Parquet saved at:", OUTPUT_DIR)

        df.show(10, truncate=False)

    finally:
        spark.stop()


if __name__ == "__main__":
    process_telecom_data()
