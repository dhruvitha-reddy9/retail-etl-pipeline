# RETAIL ETL PIPELINE USING GOOGLE CLOUD

# Project Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Google Cloud Platform (GCP).

The pipeline processes retail sales data from a CSV file, stores it in Cloud Storage, transforms it using a Cloud Function, and loads it into BigQuery for analysis and visualization using Looker Studio.

# Architecture

Local CSV → Cloud Storage → Cloud Function → BigQuery → Looker Dashboard

# Tech Stack

* Python
* Google Cloud Storage (GCS)
* Google Cloud Functions
* BigQuery
* Looker Studio

# Project Structure

retail-etl-project/
│
├── ingestion/
│   └── upload_to_gcs.py
│
├── cloud_function/
│   ├── main.py
│   └── requirements.txt
│
├── data/
│   └── sample.csv
│
├── scripts/
│   └── setup.sh
│
└── README.md

---

# How It Works

1. Upload CSV file to GCS bucket
2. Cloud Function is triggered automatically
3. Data is cleaned and transformed using Pandas
4. Data is loaded into BigQuery
5. Looker Studio dashboard visualizes insights

# Dashboard Features

* Total Sales
* Sales Over Time
* Product-wise Sales
* Store Performance

# Key Learnings

* Event-driven data pipelines
* GCP services integration
* Data transformation using Pandas
* BigQuery data warehousing
* Dashboard creation using Looker Studio

# Future Improvements

* Add data validation
* Use Airflow for orchestration
* Automate deployment using Terraform


# Author

Dhruvitha Sirigiri
