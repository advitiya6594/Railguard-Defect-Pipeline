from pyspark.sql import SparkSession
from pyspark.sql.functions import col


def main():
    # 1. Start Spark
    spark = SparkSession.builder \
        .appName("RailGuardMetadataETL") \
        .getOrCreate()

    # 2. Read raw metadata
    input_path = "data/raw/metadata/sample_metadata.csv"
    df = spark.read.csv(input_path, header=True, inferSchema=True)

    # 3. Simple cleaning / transformation
    # Example: filter out rows with missing image paths
    df_clean = df.filter(col("image_path").isNotNull())

    # Example: create a simple "is_defect" flag from initial_label
    df_final = df_clean.withColumn(
        "is_defect_suspected",
        (col("initial_label") == "defect_suspected").cast("boolean")
    )

    # 4. Write as Parquet (mini data lake style) to processed layer
    output_path = "data/processed/metadata_parquet"
    df_final.write.mode("overwrite").parquet(output_path)

    print("ETL completed. Processed data written to:", output_path)

    spark.stop()


if __name__ == "__main__":
    main()

