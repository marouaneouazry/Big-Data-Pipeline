#!/bin/bash
# Licensed to the Apache Software Foundation (ASF) under one or more
# contributor license agreements. See the NOTICE file distributed with
# this work for additional information regarding copyright ownership.
# The ASF licenses this file to You under the Apache License, Version 2.0
# (the "License"); you may not use this file except in compliance with
# the License. You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

THISSERVICE=metastore
export SERVICE_LIST="${SERVICE_LIST}${THISSERVICE} "

# Hadoop binary path
HADOOP=${HADOOP:-/opt/hadoop-2.7.4/bin/hadoop}
# Hive lib directory
HIVE_LIB=${HIVE_LIB:-/opt/hive/lib}

metastore() {
  echo "$(timestamp): Starting Hive Metastore Server"

  # Hive Metastore main class
  CLASS=org.apache.hadoop.hive.metastore.HiveMetaStore

  # Build classpath with all jars in Hive lib
  CLASSPATH=$(echo $HIVE_LIB/*.jar | tr ' ' ':')

  # Hadoop options
  export HADOOP_CLIENT_OPTS="-Dproc_metastore $HADOOP_CLIENT_OPTS"
  export HADOOP_OPTS="$HIVE_METASTORE_HADOOP_OPTS $HADOOP_OPTS"

  # Execute Hive Metastore
  exec "$HADOOP" jar "$CLASSPATH" "$CLASS" "$@"
}

metastore_help() {
  metastore -h
}

timestamp() {
  date +"%Y-%m-%d %T"
}
