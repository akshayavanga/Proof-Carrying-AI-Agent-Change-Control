
# Proof-Carrying AI – Agent Change Control

## Overview
Proof-Carrying AI is a security-focused system designed to verify AI agent configurations before allowing execution. It detects configuration changes using SHA-256 fingerprints and records verification events.

## Problem Statement
AI agents can undergo unauthorized configuration changes, potentially introducing security risks. This project demonstrates a configuration integrity verification mechanism to identify unexpected changes.

## Solution
The system registers an AI agent's configuration, generates a SHA-256 fingerprint, and compares future configurations against the registered fingerprint.

## Features
- AI agent registration
- SHA-256 configuration fingerprinting
- Configuration integrity verification
- ALLOW/BLOCK decisions
- Audit event logging
- Web-based dashboard

## Technology Stack
- Python
- Flask
- HTML
- CSS
- JavaScript
- SHA-256

## Project Structure
```text
Proof-Carrying-AI-Agent-Change-Control/
├── backend/
│   └── app.py
├── frontend/
│   └── index.html
├── requirements.txt
└── README.md
```

## Setup Instructions

### Prerequisites
- Python 3.9 or above
- Git

### 1. Clone the repository
```bash
git clone YOUR_REPOSITORY_URL
cd YOUR_REPOSITORY_NAME
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python backend/app.py
```

### 4. Open the dashboard
Visit:
http://127.0.0.1:5000

## Usage
1. Register an AI agent with its configuration.
2. Submit the same configuration for verification.
3. The system returns ALLOW when the fingerprint matches.
4. A modified or unregistered configuration returns BLOCK.
5. View recorded events in Audit History.

## Current Limitations
- Audit events and registered agents are stored in memory.
- Data is reset when the server restarts.
- The current implementation demonstrates configuration integrity checking and does not provide independent cryptographic proof verification.

## Future Enhancements
- Persistent database storage
- Cryptographically signed verification receipts
- Approval workflows
- Configuration rollback
- git clone https://github.com/akshayavanga/Proof-Carrying-AI-Agent-Change-Control.git
cd Proof-Carrying-AI-Agent-Change-Control
