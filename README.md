# RailGuard – Railcar Defect Detection and Analytics Pipeline

This project is an end-to-end prototype inspired by automated train inspection systems.
It combines **PySpark-based ETL**, a **mini data-lake style layout**, and **YOLO-based object detection**
to explore how defect detection on railcars could be automated and analyzed.

## Tech stack

- Python, PyTorch, YOLOv8, OpenCV
- PySpark (Spark)
- Parquet-based "processed" data layout
- Shell scripts for simple pipeline orchestration

## Current features (Phase 1)

- Spark ETL job that:
  - Reads raw image metadata from `data/raw/metadata/sample_metadata.csv`
  - Cleans and enriches the data (e.g., defect flags)
  - Writes analytics-ready Parquet files to `data/processed/metadata_parquet`

- Object detection module that:
  - Uses a pretrained YOLOv8 model
  - Runs inference on images in `data/raw/images/`
  - Saves annotated images (with bounding boxes) in `outputs/detections/`

More phases will add:
- Basic unit tests and CI pipeline
- Richer dataset and model experiments
- Experiments with active learning / few-shot learning for low-label settings
