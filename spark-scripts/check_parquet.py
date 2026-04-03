from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("CheckBronze").getOrCreate()

tables = ["accounts", "customers", "loans", "transactions"]

for t in tables:
    path = f"hdfs://namenode:8020/datalake/bronze/parquet/{t}.parquet"
    df = spark.read.parquet(path)
    print(f"{t}: {df.count()} rows")
    df.show(5)

spark.stop()
