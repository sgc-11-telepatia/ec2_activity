# FastAPI EC2 - Person Data Storage API

A FastAPI application deployed on AWS EC2 that stores person data as JSON files in an S3 bucket. This project demonstrates cloud deployment, RESTful API design, and AWS service integration.

## Table of Contents
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Local Development Setup](#local-development-setup)
- [AWS Setup](#aws-setup)
- [EC2 Deployment](#ec2-deployment)
- [API Usage](#api-usage)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

## Features

- RESTful POST endpoint to insert person data
- Data validation using Pydantic
- Automatic storage in AWS S3 as JSON files
- Returns count of total files in bucket
- Systemd service for production deployment
- Automated setup script for EC2 instances

## Prerequisites

**Local Development:**
- Python 3.9+
- pip and venv
- AWS account with S3 bucket created

**AWS Deployment:**
- AWS account
- EC2 instance (Ubuntu recommended)
- S3 bucket
- IAM role with S3 permissions attached to EC2 instance

## Local Development Setup

### 1. Clone the Repository

```bash
git clone <your-repo-url>
cd EC2_activity
```

### 2. Create Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```bash
BUCKET_NAME = 'your-s3-bucket-name'
```

### 5. Configure AWS Credentials (Local Only)

For local development, configure AWS credentials:

```bash
aws configure
```

Enter your AWS Access Key ID, Secret Access Key, and default region.

### 6. Run the Application

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## AWS Setup

### 1. Create S3 Bucket

```bash
aws s3 mb s3://your-bucket-name
```

Or create via AWS Console: S3 > Create bucket

### 2. Create IAM Role for EC2

Create an IAM role with the following policy:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject",
        "s3:ListBucket"
      ],
      "Resource": [
        "arn:aws:s3:::your-bucket-name",
        "arn:aws:s3:::your-bucket-name/*"
      ]
    }
  ]
}
```

### 3. Launch EC2 Instance

1. Launch Ubuntu Server (t2.micro for free tier)
2. Attach the IAM role created above
3. Configure Security Group to allow:
   - SSH (port 22) from your IP
   - Custom TCP (port 8000) from anywhere (0.0.0.0/0)
4. Download the `.pem` key pair file

## EC2 Deployment

### 1. Update Configuration

Before deploying, update `config.sh` line 9 with your GitHub repository URL:

```bash
git clone https://github.com/your-username/your-repo.git
```

### 2. Connect to EC2 Instance

```bash
chmod 400 your-key.pem
ssh -i your-key.pem ubuntu@<EC2_PUBLIC_IP>
```

### 3. Upload and Run Setup Script

**Option A: Clone from GitHub (Recommended)**

```bash
git clone https://github.com/your-username/your-repo.git
cd your-repo
chmod +x config.sh
./config.sh
```

**Option B: Upload files via SCP**

```bash
scp -i your-key.pem config.sh ubuntu@<EC2_PUBLIC_IP>:~
scp -i your-key.pem -r . ubuntu@<EC2_PUBLIC_IP>:~/app
ssh -i your-key.pem ubuntu@<EC2_PUBLIC_IP>
chmod +x config.sh
./config.sh
```

### 4. Verify Service is Running

```bash
sudo systemctl status fastapi.srv
```

View logs:
```bash
sudo journalctl -u fastapi.srv -f
```

## API Usage

### Endpoint: POST /insert

**Request:**

```bash
curl -X POST http://<EC2_PUBLIC_IP>:8000/insert \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "age": 25,
    "email": "john@example.com"
  }'
```

**Successful Response:**

```json
{
  "message": "Data saved",
  "total_files": 5
}
```

**Validation Error Response (422):**

```json
{
  "detail": [
    {
      "type": "value_error",
      "loc": ["body", "age"],
      "msg": "Age must be positive"
    }
  ]
}
```

### Data Validation Rules

- `name`: string, required
- `age`: integer, must be positive (> 0)
- `email`: string, must contain '@' symbol

### Testing Examples

**Valid request:**
```bash
curl -X POST http://localhost:8000/insert \
  -H "Content-Type: application/json" \
  -d '{"name": "Maria Garcia", "age": 30, "email": "maria@example.com"}'
```

**Invalid age:**
```bash
curl -X POST http://localhost:8000/insert \
  -H "Content-Type: application/json" \
  -d '{"name": "John", "age": -5, "email": "john@example.com"}'
```

**Invalid email:**
```bash
curl -X POST http://localhost:8000/insert \
  -H "Content-Type: application/json" \
  -d '{"name": "Jane", "age": 25, "email": "invalid-email"}'
```

## Project Structure

```
EC2_activity/
├── main.py                      # FastAPI application
├── requirements.txt             # Python dependencies
├── fastapi.srv                  # Systemd service file
├── config.sh                    # EC2 setup script
├── .env                         # Environment variables (not in git)
├── .gitignore                   # Git ignore rules
├── README.md                    # This file
├── CLAUDE.md                    # Claude Code guidance
├── AWS_Services_Comparison.md   # AWS services comparison
└── venv/                        # Virtual environment (not in git)
```

## Troubleshooting

### Service won't start

Check logs:
```bash
sudo journalctl -u fastapi.srv -n 50
```

Verify paths in `fastapi.srv` match your setup.

### S3 Permission Errors

Verify:
1. EC2 instance has IAM role attached
2. IAM role has correct S3 permissions
3. Bucket name in `.env` is correct

Check IAM role:
```bash
curl http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

### Cannot connect to EC2

Verify:
1. Security group allows port 8000 from your IP
2. Service is running: `sudo systemctl status fastapi.srv`
3. Using correct public IP address

### Local AWS credentials error

Configure AWS CLI:
```bash
aws configure
```

Or set environment variables:
```bash
export AWS_ACCESS_KEY_ID=your_key
export AWS_SECRET_ACCESS_KEY=your_secret
export AWS_DEFAULT_REGION=us-east-1
```

### Python/pip version issues

Ensure Python 3.9+:
```bash
python3 --version
pip --version
```

Update pip:
```bash
pip install --upgrade pip
```

## Managing the Service

**Start service:**
```bash
sudo systemctl start fastapi.srv
```

**Stop service:**
```bash
sudo systemctl stop fastapi.srv
```

**Restart service:**
```bash
sudo systemctl restart fastapi.srv
```

**Enable on boot:**
```bash
sudo systemctl enable fastapi.srv
```

**Disable on boot:**
```bash
sudo systemctl disable fastapi.srv
```

## Security Notes

- Never commit `.env` file or `.pem` keys to GitHub
- Use IAM roles instead of hardcoded credentials on EC2
- Restrict Security Group rules to necessary IPs in production
- Keep dependencies updated regularly

## License

This project is for educational purposes as part of Universidad EIA's Operating Systems course.
