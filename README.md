# 🛒 Retail ETL Pipeline using Google Cloud

# Project Overview

This project demonstrates an end-to-end **ETL (Extract, Transform, Load)** pipeline built using **Google Cloud Platform (GCP)**.

The pipeline ingests retail sales data from a CSV file, stores it in **Cloud Storage**, processes and transforms it using a **Cloud Function**, and loads it into **BigQuery** for analytics and visualization using **Looker Studio**.


# Architecture

Local CSV → Cloud Storage → Cloud Function → BigQuery → Looker Studio Dashboard


# Tech Stack

* **Python** (Data processing)
* **Google Cloud Storage (GCS)** (Data ingestion)
* **Google Cloud Functions** (Serverless transformation)
* **BigQuery** (Data warehouse)
* **Looker Studio** (Data visualization)


# Project Structure

```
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
├── images/
│   └── (dashboard screenshots)
│
└── README.md
```


# How It Works

1. CSV file is uploaded to a **GCS bucket**
2. Upload triggers a **Cloud Function**
3. Data is cleaned and transformed using **Pandas**
4. Processed data is loaded into **BigQuery**
5. **Looker Studio** connects to BigQuery for visualization


# Data Visualization (Looker Studio)

The processed data is visualized using **Looker Studio**, enabling interactive dashboards and business insights.

# Key Visualizations

* **Total Revenue (Scorecard)**
  Displays overall sales performance

* **Sales Over Time (Line Chart)**
  Shows trends and patterns in sales

* **Product Performance (Bar Chart)**
  Identifies top-performing products

* **Store Performance (Bar Chart)**
  Compares sales across stores

* **Category Distribution (Pie Chart)**
  Highlights contribution of different categories


# Insights Generated

* Identify top-selling products
* Analyze sales trends over time
* Compare store-wise performance
* Understand revenue distribution


# Key Learnings

* Building event-driven data pipelines
* Integrating multiple GCP services
* Serverless data processing with Cloud Functions
* Data warehousing with BigQuery
* Creating dashboards with Looker Studio
* Automating infrastructure using shell scripts


## 🔮 Future Improvements

* Add data validation and error handling
* Implement workflow orchestration using Airflow
* Use Terraform for Infrastructure as Code (IaC)
* Add CI/CD pipeline for deployment


# Author

**Dhruvitha Sirigiri**
