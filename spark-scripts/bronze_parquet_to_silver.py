from pyspark.sql import SparkSession
from py4j.java_gateway import java_import

# -------------------- Spark Session --------------------
spark = SparkSession.builder \
    .appName("BronzeToSilverIceberg") \
    .config("spark.sql.catalog.hive_iceberg", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.hive_iceberg.type", "hive") \
    .config("spark.sql.catalog.hive_iceberg.uri", "thrift://hive-metastore:9083") \
    .enableHiveSupport() \
    .getOrCreate()

# -------------------- Create Database --------------------
spark.sql("CREATE DATABASE IF NOT EXISTS hive_iceberg.silver_db")

# -------------------- HDFS Paths --------------------
bronze_parquet_base = "hdfs://namenode:8020/datalake/bronze/parquet/"

# -------------------- HDFS Access --------------------
java_import(spark._jvm, 'org.apache.hadoop.fs.FileSystem')
java_import(spark._jvm, 'org.apache.hadoop.fs.Path')
fs = spark._jvm.FileSystem.get(spark._jsc.hadoopConfiguration())

status = fs.listStatus(spark._jvm.Path(bronze_parquet_base))

# -------------------- Process each directory --------------------
for fileStatus in status:
    path = fileStatus.getPath().toString()
    table_name = path.split("/")[-1].replace(".parquet", "")
    print(f"Processing {path} → hive_iceberg.silver_db.{table_name}")
    
    # Read all Parquet files inside the directory
    df = spark.read.parquet(path)
    
    # Write to Iceberg silver table
    df.writeTo(f"hive_iceberg.silver_db.{table_name}").createOrReplace()
    
    print(f"Saved silver table: hive_iceberg.silver_db.{table_name}")

# -------------------- Stop Spark --------------------
spark.stop()
