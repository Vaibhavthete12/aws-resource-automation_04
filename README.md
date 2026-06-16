# AWS Resource Automation using Python & Boto3 🚀

## Project Overview

Developed an AWS Infrastructure Automation project to automatically provision AWS cloud resources using **Python** and **Boto3 SDK** without manually using AWS Console.

The project automates creation of:

* Amazon S3 Bucket
* AWS IAM User
* Amazon EC2 Instance

A single Python script provisions complete AWS infrastructure through AWS APIs.

---

## AWS Services Used

* AWS IAM
* Amazon S3
* Amazon EC2
* Python
* Boto3 SDK
* AWS CLI

---

## Real AWS Resources Created

The following AWS resources were automatically created during execution.

| AWS Service          | Resource Name Used                     |
| -------------------- | -------------------------------------- |
| S3 Bucket            | `vaibhav-automation-bucket-2026`       |
| Final S3 Bucket      | `vaibhav-final-automation-bucket-2026` |
| IAM User             | `automation-user`                      |
| Final IAM User       | `automation-user-final`                |
| EC2 Instance Type    | `t3.micro`                             |
| AWS Region           | `ap-south-1`                           |
| AWS IAM Account User | `Vaibhav_18`                           |

---

## Architecture Flow

```text
Local Machine (VS Code)
          ↓
Python main.py
          ↓
Boto3 SDK
          ↓
AWS API Requests
 ┌────────┼─────────┐
 ↓        ↓         ↓
IAM      S3        EC2
User    Bucket    Instance
Created Created   Launched
```

---

## Project Structure

```text
aws-resource-automation
│
├── create_s3.py
├── create_iam.py
├── launch_ec2.py
├── main.py
├── requirements.txt
├── README.md
└── screenshots
```

---

## Step 1 — Amazon S3 Automation

Created S3 bucket automatically using Python and Boto3.

Resource Created:

```text
vaibhav-automation-bucket-2026
```

Output:

```bash
python create_s3.py

S3 Bucket Created Successfully
```

Verify in AWS Console:

```text
AWS Console → S3 → Buckets
```

---

## Step 2 — AWS IAM Automation

Created IAM user automatically using AWS IAM API.

Resource Created:

```text
automation-user
automation-user-final
```

Output:

```bash
python create_iam.py

IAM User Created Successfully
```

Verify in AWS Console:

```text
AWS Console → IAM → Users
```

---

## Step 3 — Amazon EC2 Automation

Launched EC2 instance automatically using Python script.

Configuration Used:

```text
Instance Type → t3.micro
Region → ap-south-1
```

Output:

```bash
python launch_ec2.py

EC2 Instance Created Successfully
```

Verify in AWS Console:

```text
AWS Console → EC2 → Instances
```

---

## Step 4 — Full Infrastructure Automation

Combined all scripts into one automation workflow.

Execution Command:

```bash
python main.py
```

Output:

```bash
S3 Bucket Created Successfully
IAM User Created Successfully
EC2 Instance Created Successfully
All AWS Resources Created Successfully
```

Resources Created Automatically:

```text
S3 Bucket → vaibhav-final-automation-bucket-2026

IAM User → automation-user-final

EC2 Instance → t3.micro
```

---

## AWS Console Verification

After running `main.py`

Check these resources.

### Amazon S3

```text
AWS Console → S3
```

Look for:

```text
vaibhav-final-automation-bucket-2026
```

---

### AWS IAM

```text
AWS Console → IAM → Users
```

Look for:

```text
automation-user-final
```

---

### Amazon EC2

```text
AWS Console → EC2 → Instances
```

Look for:

```text
Running EC2 Instance
Instance Type → t3.micro
```

---

## Screenshots Folder

Store proof screenshots.

```text
screenshots/
```

Add:

```text
s3-bucket-created.png
iam-user-created.png
ec2-instance-running.png
python-main-output.png
architecture-diagram.png
```

---

## Resume Description

Built AWS infrastructure automation scripts using Python and Boto3 SDK to automatically provision **Amazon S3 buckets, IAM users, and EC2 instances**, eliminating manual AWS console configuration and implementing Infrastructure as Code principles for automated cloud deployment.

---

## Tech Stack

Python | AWS IAM | Amazon S3 | Amazon EC2 | AWS CLI | Boto3 | Cloud Automation | Infrastructure as Code

---

## Author

Vaibhav Thete

GitHub: https://github.com/Vaibhavthete12
