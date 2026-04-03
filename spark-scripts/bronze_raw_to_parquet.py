from pyspark.sql import SparkSession
from py4j.java_gateway import java_import

# Configure SparkSession
spark = SparkSession.builder \
    .appName("BronzeRawToParquet") \
    .master("spark://spark:7077") \
    .config("spark.hadoop.fs.defaultFS", "hdfs://namenode:8020") \
    .config("spark.sql.warehouse.dir", "hdfs://namenode:8020/spark-warehouse") \
    .getOrCreate()

raw_base = "hdfs://namenode:8020/datalake/bronze/raw/"
parquet_base = "hdfs://namenode:8020/datalake/bronze/parquet/"

# Get HDFS FileSystem
java_import(spark._jvm, 'org.apache.hadoop.fs.FileSystem')
java_import(spark._jvm, 'org.apache.hadoop.fs.Path')
fs = spark._jvm.FileSystem.get(spark._jsc.hadoopConfiguration())

status = fs.listStatus(spark._jvm.Path(raw_base))

files = []
for fileStatus in status:
    path = fileStatus.getPath().toString()
    if path.endswith(".csv"):
        files.append(path)

for raw_path in files:
    name = raw_path.split("/")[-1].replace(".csv", "")
    parquet_path = f"{parquet_base}{name}.parquet"

    print(f"Processing {raw_path} → {name}.parquet")

    df = spark.read.option("header", "true").csv(raw_path)
    df.write.mode("overwrite").parquet(parquet_path)

    print(f"Saved {name}.parquet at {parquet_path}")

spark.stop()
