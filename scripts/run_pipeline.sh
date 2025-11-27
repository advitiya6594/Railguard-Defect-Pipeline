#!/usr/bin/env bash
set -e

echo "Running Spark ETL ..."
python src/etl/spark_etl.py

echo "Running object detection ..."
python src/cv/run_inference.py

echo "Pipeline finished."

