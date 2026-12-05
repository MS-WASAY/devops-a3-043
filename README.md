# COMSATS Assignment Submission Portal — Jenkins CI Pipeline (SP23-BCS-043)

Automated Continuous Integration (CI) pipeline using **Jenkins Controller-Agent architecture** in Docker for the COMSATS Assignment Submission Portal (`CSC418 - DevOps for Cloud Computing`).

## Prerequisites
- Windows 11 with Docker Desktop (WSL 2 backend)
- Python 3.11+
- Git & GitHub account

## 1. Local Application & Test Execution
```bash
# Install dependencies
pip install -r requirements.txt

# Run the Assignment Submission Portal
uvicorn app:app --reload

# Run automated tests
pytest -v