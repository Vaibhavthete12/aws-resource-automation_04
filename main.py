import boto3


def create_s3():

    s3 = boto3.client("s3")

    bucket_name = "vaibhav-final-automation-bucket-2026"

    s3.create_bucket(
        Bucket=bucket_name,
        CreateBucketConfiguration={
            "LocationConstraint": "ap-south-1"
        }
    )

    print("S3 Bucket Created Successfully")


def create_iam():

    iam = boto3.client("iam")

    iam.create_user(
        UserName="automation-user-final"
    )

    print("IAM User Created Successfully")


def launch_ec2():

    ec2 = boto3.resource("ec2")

    ec2.create_instances(
        ImageId="ami-0f58b397bc5c1f2e8",
        MinCount=1,
        MaxCount=1,
        InstanceType="t3.micro"
    )

    print("EC2 Instance Created Successfully")


# Run all functions

create_s3()
create_iam()
launch_ec2()

print("All AWS Resources Created Successfully")