from pyspark.sql import SparkSession

spark = SparkSession.builder \
    .appName("IcebergInteractive") \
    .config("spark.sql.catalog.hive_iceberg", "org.apache.iceberg.spark.SparkCatalog") \
    .config("spark.sql.catalog.hive_iceberg.type", "hive") \
    .config("spark.sql.catalog.hive_iceberg.uri", "thrift://hive-metastore:9083") \
    .config("spark.sql.catalog.hive_iceberg.warehouse", "hdfs://namenode:8020/user/hive/warehouse") \
    .getOrCreate()

print("Iceberg is ready! You can run spark.sql(...) commands now.")

spark.sql("SHOW TABLES IN hive_iceberg.default").show()  # Example

# Verify it
spark.sql("SHOW TABLES IN hive_iceberg.default").show()
spark.sql("""
INSERT INTO hive_iceberg.default.test_table VALUES
(1, 'Alice'),
(2, 'Bob')
""")
spark.sql("SELECT * FROM hive_iceberg.default.test_table").show()
spark.sql("DROP TABLE hive_iceberg.default.test_table")
spark.sql("SHOW TABLES IN hive_iceberg.default").show()
spark.stop()
