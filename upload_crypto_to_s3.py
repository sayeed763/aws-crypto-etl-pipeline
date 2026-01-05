import boto3

def upload_to_s3():
    bucket_name = "sayeed-crypto-etl-project-2026"
    file_name = "raw_crypto_data.json"
    s3_path = "bronze/raw_crypto_data.json"

    s3 = boto3.client('s3')

    try:
        print(f"⬆️ Uploading to s3://{bucket_name}/{s3_path}...")
        s3.upload_file(file_name, bucket_name, s3_path)
        print("✅ Success! Your 'Bronze' API data is in the cloud.")
    except Exception as e:
        print(f"❌ Upload failed: {e}")

if __name__ == "__main__":
    upload_to_s3()
