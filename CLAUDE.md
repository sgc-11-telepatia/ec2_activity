# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a FastAPI application designed to run on AWS EC2 that accepts person data, validates it with Pydantic, and stores it as JSON files in an S3 bucket. The project is part of a university assignment comparing AWS compute services (EC2, Lambda, Elastic Beanstalk).

## Architecture

**Single-File API (`main.py`):**
- FastAPI application with one POST endpoint: `/insert`
- Pydantic `Person` model validates incoming data (name, age, email)
- boto3 S3 client stores validated data as timestamped JSON files
- Returns file count from S3 bucket after each insert

**AWS Integration:**
- S3 bucket name loaded from `.env` file via `os.getenv('BUCKET_NAME')`
- boto3 client assumes EC2 instance has IAM role with S3 permissions
- JSON files named: `person_{timestamp}_{name}.json`

**Deployment Configuration:**
- `fastapi.srv`: systemd service file for production deployment on Ubuntu EC2
- `config.sh`: automated setup script for EC2 instance (installs dependencies, clones repo, starts service)
- Application runs on port 8000, bound to 0.0.0.0

## Development Commands

**Local Development:**
```bash
# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run development server
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

**Testing the API:**
```bash
# Test POST endpoint locally
curl -X POST http://localhost:8000/insert \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "age": 25, "email": "john@example.com"}'

# Test on EC2 instance (replace with actual EC2 public IP)
curl -X POST http://<EC2_PUBLIC_IP>:8000/insert \
  -H "Content-Type: application/json" \
  -d '{"name": "John Doe", "age": 25, "email": "john@example.com"}'
```

**EC2 Deployment:**
```bash
# On EC2 instance, run setup script
chmod +x config.sh
./config.sh

# Check service status
sudo systemctl status fastapi.srv

# View logs
sudo journalctl -u fastapi.srv -f

# Restart service after code changes
sudo systemctl restart fastapi.srv
```

## Environment Configuration

The `.env` file must contain:
```
BUCKET_NAME = 'your-bucket-name-here'
```

**Important:** The EC2 instance IAM role must have S3 permissions (`s3:PutObject`, `s3:ListBucket`) for the specified bucket.

## Key Implementation Details

**Pydantic Validation:**
- Age must be positive integer (validator: `age_must_be_positive`)
- Email must contain '@' (validator: `email_valid`)
- Validation errors return 422 status with detailed error messages

**S3 Operations:**
- `put_object`: Stores JSON with `ContentType='application/json'`
- `list_objects_v2`: Counts total files using `KeyCount` field
- Person data serialized via `person.dict()` (Pydantic v2)

**Error Handling:**
- All exceptions caught and returned as HTTP 500 with error details
- boto3 errors (missing credentials, bucket access) surface through this mechanism

## File Paths in Deployment

The `config.sh` and `fastapi.srv` files assume specific paths on the EC2 instance:
- Virtual environment: `/home/ubuntu/venv`
- Application code: `/home/ubuntu/app`
- Service file: `/etc/systemd/system/fastapi.srv`

Ensure these paths are consistent when modifying deployment configuration.

## Configuration Updates Needed

Before deploying to EC2, update `config.sh` line 9:
```bash
git clone https://github.com/your-username/your-repo.git
```
Replace with actual GitHub repository URL.
