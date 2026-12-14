
from pathlib import Path
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

BASE_DIR = Path(__file__).resolve().parents[2]

INPUT_FILE = BASE_DIR / "data" / "processed" / "clean_telecom_data.csv"
OUTPUT_DIR = BASE_DIR / "data" / "spark_processed" / "telecom_records"


def process_telecom_data():

    spark = (
        SparkSession.builder
        .appName("TelecomDataProcessing")
        .master("local[*]")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("ERROR")

    try:
        df = spark.read.csv(
            str(INPUT_FILE),
            header=True,
            inferSchema=True
        )

        print("\nOriginal Record Count:", df.count())

        # Remove duplicate records
        df = df.dropDuplicates(["record_id"])

        # Remove rows with missing essential values
        df = df.dropna(
            subset=["record_id", "customer_id", "region"]
        )

        # Ensure numeric data types
        df = (
            df.withColumn("call_duration", col("call_duration").cast("integer"))
              .withColumn("data_usage", col("data_usage").cast("double"))
              .withColumn("sms_count", col("sms_count").cast("integer"))
        )

        print("Cleaned Record Count:", df.count())

        # Save processed data in Parquet format
        df.write.mode("overwrite").parquet(str(OUTPUT_DIR))

        print("\nSpark Processing Completed!")
        print("Output:", OUTPUT_DIR)

        df.show(10, truncate=False)

    finally:
        spark.stop()


if __name__ == "__main__":
    process_telecom_data()
