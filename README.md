# Security Log Analyzer

## Overview
A Python-based cybersecurity learning project that
analyzes simulated authentication logs to identify
suspicious login activity and potential brute-force attacks.

## Features
- Authentication log parsing
- Successful and failed login tracking
- IP-based failed authentication monitoring
- Configurable detection threshold
- Automated security alerts
- Basic error handling
- Security summary reporting

## Technologies
- Python 3
- Collections module
- Pathlib module
- Simulated authentication logs

## Usage
Download the repository and run:

    python log_analyzer.py

The program reads sample_logs.txt and generates
a security analysis report.

## Detection Logic
An IP address is flagged when it reaches five
failed authentication attempts in the analyzed dataset.

The detection threshold can be modified using
FAILED_LOGIN_THRESHOLD.

## Learning Objectives
- Security event monitoring
- Authentication log analysis
- Brute-force detection fundamentals
- Python file handling
- Security automation
- SOC analyst fundamentals

## Limitations
This is an educational, rule-based detection tool.
It does not perform real-time monitoring, analyze
time windows, or confirm that an attack has occurred.

All sample logs are fictional and use IP addresses
reserved for documentation.

## Development
Developed as an AI-assisted cybersecurity learning project.

