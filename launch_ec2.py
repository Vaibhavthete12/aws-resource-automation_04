import boto3

# connect to EC2
ec2 = boto3.resource("ec2")

# launch instance
instance = ec2.create_instances(
    ImageId="ami-0f58b397bc5c1f2e8",
    MinCount=1,
    MaxCount=1,
    InstanceType="t3.micro"
)

print("EC2 Instance Created Successfully")