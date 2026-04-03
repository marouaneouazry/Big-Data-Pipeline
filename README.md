# Big Data Pipeline Project

A comprehensive big data pipeline implementing a modern data lake architecture with distributed storage, processing, and workflow orchestration.

## Architecture Overview

This project implements a complete data processing pipeline using industry-standard big data technologies organized in a medallion architecture:

### 🏗️ Infrastructure Components

#### Storage Layer
- **HDFS** (Hadoop Distributed File System) - Distributed storage for raw and processed data
- **Hive** with MySQL metastore - Data warehousing and metadata management
- **Apache Iceberg** - Modern table format for reliable data management

#### Processing Layer
- **Apache Spark** - Distributed data processing and ETL operations
- **Apache NiFi** - Data ingestion and flow management
- **Apache Airflow** - Workflow orchestration and job scheduling

### 🔄 Data Pipeline Stages

#### Bronze Layer (Raw Data)
- Raw CSV files ingested into HDFS
- Converted to Parquet format for efficient storage
- Location: `hdfs://namenode:8020/datalake/bronze/`

#### Silver Layer (Processed Data)
- Cleaned and structured data
- Stored as Iceberg tables in Hive
- Location: `hive_iceberg.silver_db.*`

#### Gold Layer (Business Ready)
- Aggregated and business-optimized data
- Ready for analytics and reporting

## � Security Setup

Before running this project, you must configure your environment:

### 1. Environment Variables

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Then edit `.env` and set secure values:
- **MYSQL_ROOT_PASSWORD**: Secure root password for MySQL
- **MYSQL_PASSWORD**: Secure Hive password
- **AIRFLOW__CORE__FERNET_KEY**: Generate with `openssl rand -base64 32`

### 2. Hive Configuration

Copy the Hive configuration template:

```bash
cp docker/hive/hive-site.xml.example docker/hive/hive-site.xml
```

### ⚠️ Important Security Notes

- **Never commit** `.env` or `hive-site.xml` files to Git
- The `.gitignore` file is configured to exclude sensitive files
- Always use environment variables for credentials
- Use strong, unique passwords for production deployments

## �🚀 Quick Start

### Prerequisites
- Docker and Docker Compose installed
- At least 8GB RAM available
- Sufficient disk space for data processing

### Running the Pipeline

1. **Start all services:**
```bash
docker-compose up -d
```

2. **Check service status:**
```bash
docker-compose ps
```

3. **Access Web UIs:**
- Hadoop Namenode: http://localhost:9870
- Spark Master: http://localhost:8082
- NiFi: http://localhost:8095
- Airflow: http://localhost:8088
- Hive Server2: localhost:10000 (JDBC connection)

## 📊 Data Processing Scripts

### Bronze Layer Processing
- `bronze_raw_to_parquet.py` - Converts raw CSV files to Parquet format
- Automatically discovers and processes all CSV files in the bronze raw directory

### Silver Layer Processing  
- `bronze_parquet_to_silver.py` - Transforms Parquet files to Iceberg tables
- Creates structured tables in the silver database

## 🔧 Service Configuration

### Port Mappings
| Service | Port | Description |
|---------|------|-------------|
| Hadoop Namenode | 9870 | HDFS Web UI |
| Hadoop Namenode RPC | 9000 | HDFS RPC |
| MySQL | 3306 | Hive Metastore DB |
| Hive Metastore | 9083 | Metastore Service |
| Hive Server2 | 10000 | JDBC/ODBC Interface |
| NiFi | 8095 | Data Flow UI |
| Spark Master | 8082 | Spark Web UI |
| Spark Master RPC | 7077 | Spark Cluster |
| Spark Worker | 8084 | Worker UI |
| Airflow | 8088 | Workflow UI |

## 📁 Project Structure

```
bigdata-pipeline/
├── docker-compose.yml          # Service orchestration
├── docker/                     # Configuration files
│   ├── airflow/               # Airflow DAGs and configs
│   ├── hadoop/                # Hadoop configuration
│   ├── hive/                  # Hive configuration
│   └── mysql/                 # MySQL initialization
├── spark-scripts/             # Spark processing scripts
│   ├── bronze_raw_to_parquet.py
│   ├── bronze_parquet_to_silver.py
│   └── check_parquet.py
├── data/                      # Local data directory
└── airflow/                   # Airflow DAGs directory
```

## 🛠️ Usage Examples

### Running Spark Scripts
```bash
# Execute bronze layer processing
docker exec spark spark-submit --master spark://spark:7077 /opt/spark-scripts/bronze_raw_to_parquet.py

# Execute silver layer processing  
docker exec spark spark-submit --master spark://spark:7077 /opt/spark-scripts/bronze_parquet_to_silver.py
```

### Hive Queries
```bash
# Connect to Hive Server2
docker exec -it hive-server2 beeline -u jdbc:hive2://localhost:10000

# List databases
SHOW DATABASES;

# Query silver tables
SELECT * FROM hive_iceberg.silver_db.your_table LIMIT 10;
```

## 🔍 Monitoring and Troubleshooting

### Check Service Logs
```bash
# View logs for specific service
docker-compose logs -f [service-name]

# Example: Check Spark logs
docker-compose logs -f spark
```

### Common Issues
1. **Memory Issues**: Ensure sufficient RAM (8GB+) allocated to Docker
2. **Port Conflicts**: Check if ports are already in use
3. **HDFS Initialization**: Wait for Namenode to fully start before processing data

## 📈 Pipeline Status

To verify if the pipeline is working correctly:

1. **Check all containers are running:**
```bash
docker-compose ps
```

2. **Verify HDFS is accessible:**
```bash
docker exec namenode hdfs dfs -ls /
```

3. **Test Spark connectivity:**
```bash
docker exec spark spark-submit --master spark://spark:7077 --version
```

4. **Check Hive metastore:**
```bash
docker exec hive-metastore hive --service metastore -status
```

## 🤝 Contributing

1. Add new data sources to the `data/` directory
2. Create new Spark scripts in `spark-scripts/`
3. Define Airflow DAGs in `airflow/dags/`
4. Update configurations in `docker/` as needed

## 📝 License

This project is for educational and demonstration purposes.