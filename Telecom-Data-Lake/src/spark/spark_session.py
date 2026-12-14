from pyspark.sql import SparkSession

def create_spark_session():
    spark = (
        SparkSession.builder
        .appName("TelecomDataLake")
        .master("local[*]")
        .config("spark.sql.shuffle.partitions", "4")
        .getOrCreate()
    )

    spark.sparkContext.setLogLevel("WARN")
    return spark

if __name__ == "__main__":
    spark = create_spark_session()

    print("Spark Session Created Successfully!")
    print("Spark Version:", spark.version)

    spark.stop()
