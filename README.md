# 🤖 AWS Resource Automation using Python & Boto3

![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Python](https://img.shields.io/badge/Python-Automation-blue)
![Boto3](https://img.shields.io/badge/AWS-Boto3-yellow)
![EC2](https://img.shields.io/badge/Amazon-EC2-green)
![Status](https://img.shields.io/badge/Project-Completed-success)

---

## 🚀 Project Overview

Managing cloud resources manually through the AWS Console can be repetitive, time-consuming, and inefficient.

This project automates AWS infrastructure provisioning using **Python** and the **Boto3 SDK**, allowing AWS resources to be created programmatically without manually clicking through the AWS Console.

Using automation scripts, I automatically provisioned:

• Amazon S3 Bucket
• AWS IAM User
• Amazon EC2 Instance

This project helped me understand how companies automate infrastructure deployment using **Infrastructure as Code (IaC)** principles.

---

## ❗ Problem Statement

Manual cloud management creates challenges:

❌ Repetitive manual configuration
❌ Slow infrastructure deployment
❌ Human errors during setup
❌ Difficult resource management at scale
❌ Inefficient cloud operations

### Solution

Automate AWS resource creation using Python scripts.

Benefits:

✅ Faster deployment
✅ No manual AWS Console work
✅ Infrastructure automation
✅ Reusable cloud deployment scripts
✅ Reduced human errors

---

## 🏗️ Architecture Flow

```text
Local Machine (VS Code)
          │
          ▼
Python Automation Script
          │
          ▼
Boto3 SDK
          │
          ▼
AWS API Requests
 ┌────────┼─────────┐
 ▼        ▼         ▼
IAM      S3        EC2
User    Bucket    Instance
Created Created   Launched
```

---

## 📸 Project Screenshots

### 🏗️ Architecture Diagram

<img src="ScreenShots/Architecutrr_04.png" width="900">

---

### 📦 Amazon S3 Bucket Created

<img src="ScreenShots/buket.png" width="900">

---

### 👤 IAM Users Created

<img src="ScreenShots/IAM_users.png" width="900">

---

### 🖥️ EC2 Instance Created

<img src="ScreenShots/EC2_Instance.png" width="900">

---

### 💻 Terminal Output

<img src="ScreenShots/terminal.png" width="900">

---

## ☁️ AWS Services Used

### Amazon S3

Used to create cloud storage buckets programmatically.

Purpose:

• Store files in cloud
• Automate bucket creation

---

### AWS IAM

Used to manage AWS users and permissions.

Purpose:

• Create IAM users automatically
• Manage cloud security access

---

### Amazon EC2

Used to launch cloud virtual machines.

Purpose:

• Automatically provision virtual servers
• Deploy compute infrastructure

---

### Python + Boto3 SDK

Python AWS SDK used for automation.

Purpose:

• Connect Python with AWS APIs
• Create AWS resources automatically

---

## ⚙️ Project Workflow

### Step 1 — Automate S3 Bucket Creation

Python script:

```bash
python create_s3.py
```

Result:

```text
S3 Bucket Created Successfully
```

---

### Step 2 — Automate IAM User Creation

Python script:

```bash
python create_iam.py
```

Result:

```text
IAM User Created Successfully
```

---

### Step 3 — Automate EC2 Launch

Python script:

```bash
python launch_ec2.py
```

Result:

```text
EC2 Instance Created Successfully
```

---

### Step 4 — Full Infrastructure Automation

Combined all scripts.

Command:

```bash
python main.py
```

Result:

```text
S3 Bucket Created Successfully
IAM User Created Successfully
EC2 Instance Created Successfully
All AWS Resources Created Successfully
```

---

## 🎯 Real AWS Resources Created

Resources provisioned automatically:

### Amazon S3 Bucket

```text
vaibhav-automation-bucket-2026
vaibhav-final-automation-bucket-2026
```

### IAM Users

```text
automation-user
automation-user-final
```

### EC2 Instance

```text
Instance Type → t3.micro
Region → ap-south-1
```

---

## 🎯 Key Features

✅ Automatic AWS Resource Creation
✅ No Manual AWS Console Usage
✅ Infrastructure as Code Principles
✅ API Driven Cloud Automation
✅ Faster Infrastructure Deployment
✅ Reduced Human Error

---

## 📚 Skills Learned

Through this project I learned:

✅ Python Automation
✅ AWS Boto3 SDK
✅ Amazon S3 Management
✅ IAM User Automation
✅ EC2 Automation
✅ AWS CLI Configuration
✅ Infrastructure as Code Concepts
✅ API Based Cloud Automation

---

## 🔄 Project Workflow Diagram

```text
Python Script
     │
     ▼
Boto3 SDK
     │
     ▼
AWS API Calls
 ┌────┼────┐
 ▼    ▼    ▼
S3   IAM  EC2
```

---

## 🌍 Real World Use Cases

This type of automation is used in:

• DevOps Infrastructure Automation
• Cloud Resource Provisioning
• Automated Deployment Pipelines
• Infrastructure as Code Systems
• Enterprise Cloud Operations

Used by companies managing large cloud infrastructure environments.

---

## 🚀 Future Improvements

This project can be improved by adding:

• Lambda Automation
• CloudFormation Templates
• Terraform Integration
• Auto Resource Deletion
• Multi Region Deployment
• CI/CD Pipeline Integration
• CloudWatch Monitoring

---

## 🛠️ Tech Stack

Python • AWS IAM • Amazon S3 • Amazon EC2 • AWS CLI • Boto3 • Infrastructure Automation • Cloud APIs

---

## 📊 Project Outcome

Successfully automated AWS resource creation using Python.

Achieved:

✔ Automatic S3 Bucket Creation
✔ Automatic IAM User Creation
✔ Automatic EC2 Launch
✔ Infrastructure as Code Implementation
✔ Faster AWS Resource Deployment

---

## 👨‍💻 Author

**Vaibhav Thete**

GitHub:
https://github.com/Vaibhavthete12

LinkedIn:
https://www.linkedin.com/in/vaibhav-thete-b27734301/

---

## 🎉 Final Conclusion

This project helped me understand how cloud infrastructure can be automated using **Python and AWS APIs**.

By combining **Python, Boto3, EC2, S3, and IAM**, I learned how modern cloud engineers build automated systems instead of managing infrastructure manually.

It gave me hands-on experience with **Infrastructure as Code, cloud automation, and production-style AWS deployment**.
