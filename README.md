# Case Management System - CSE325 Assignment

## Project Overview
Web application demonstrating CodeQL integration for AI-driven regression testing across two development sprints.

### Modules
- **Module 1**: Authentication & Case Creation
- **Module 2**: Case Dashboard & File Handling

### Technology Stack
- Python 3.x
- Flask Web Framework
- SQLite Database
- GitHub CodeQL

## Sprint 1: Initial Development (Vulnerable Code)
This sprint contains intentional security vulnerabilities for CodeQL detection:
- SQL Injection in authentication module
- Path Traversal in file handling module

## Sprint 2: Security Fixes & Regression Testing
Applied security fixes and verified through automated CodeQL regression testing.

## Running Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

Access at: http://localhost:5000

## Test Credentials
- Username: `admin` / Password: `admin123`
- Username: `user1` / Password: `pass123`

## Security Note
⚠️ This project contains intentional vulnerabilities for educational purposes. DO NOT deploy to production.
