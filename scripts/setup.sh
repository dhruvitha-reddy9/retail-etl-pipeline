#!/bin/bash

# 🚀 Retail ETL Project Setup Script

echo "Starting GCP setup..."

# Set your project ID
PROJECT_ID=$(gcloud config get-value project)

echo "Using Project: $PROJECT_ID"


# Enable APIs
echo "Enabling required APIs..."

gcloud services enable storage.googleapis.com
gcloud services enable bigquery.googleapis.com
gcloud services enable cloudfunctions.googleapis.com
gcloud services enable eventarc.googleapis.com


# Create GCS Bucket
BUCKET_NAME="retail-sales-bucket-$PROJECT_ID"

echo "Creating bucket: $BUCKET_NAME"

gsutil mb -l asia-south1 gs://$BUCKET_NAME


# Create BigQuery Dataset
echo "Creating BigQuery dataset..."

bq --location=US mk --dataset retail_dw


# Deploy Cloud Function
echo "Deploying Cloud Function..."

gcloud functions deploy process_sales \
--runtime python311 \
--trigger-resource $BUCKET_NAME \
--trigger-event google.storage.object.finalize \
--entry-point process_sales \
--region asia-south1 \
--memory 512MB \
--timeout 60s \
--allow-unauthenticated

echo "✅ Setup complete!"