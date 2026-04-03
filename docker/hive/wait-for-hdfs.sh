#!/bin/bash
# wait-for-hdfs.sh
echo "Waiting for HDFS to be ready..."
until hdfs dfs -ls / >/dev/null 2>&1; do
    echo "HDFS not ready yet, sleeping 5s..."
    sleep 5
done
echo "HDFS is ready!"
exec "$@"
