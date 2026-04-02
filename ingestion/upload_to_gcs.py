from google.cloud import storage

def upload():
    bucket_name = "retail-sales-bucket-dhruvitha001"  # exact match
    source_file = "data/sample.csv"
    destination_blob = "sales_raw/sample.csv"

    client = storage.Client()
    bucket = client.bucket(bucket_name)
    blob = bucket.blob(destination_blob)

    blob.upload_from_filename(source_file)

    print("Uploaded!")

upload()