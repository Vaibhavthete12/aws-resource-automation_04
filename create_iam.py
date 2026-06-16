import boto3

# connect to IAM
iam = boto3.client("iam")

# create user
response = iam.create_user(
    UserName="automation-user"
)

print("IAM User Created Successfully")