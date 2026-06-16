import boto3

# connect to S3
s3 = boto3.client("s3")

bucket_name = "vaibhav-automation-bucket-2026"

response = s3.create_bucket(
    Bucket=bucket_name,
    CreateBucketConfiguration={
        "LocationConstraint": "ap-south-1"
    }
)

print("S3 Bucket Created Successfully")