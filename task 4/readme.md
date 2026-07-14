# Phishing Detection System (URL & Email Analysis)

## Overview

The Phishing Detection System is a Python-based cybersecurity application that analyzes URLs and email content for common phishing indicators using rule-based detection techniques.

The application examines multiple security factors such as URL structure, suspicious keywords, insecure protocols, multiple subdomains, URL shortening services, and IP-based domains to determine the likelihood of a phishing attempt.

Based on the analysis, the system assigns a risk score and classifies the input as **SAFE**, **MEDIUM RISK**, or **SUSPICIOUS**, while providing appropriate security recommendations.

---

## Features

- URL Phishing Analysis
- Email Text Analysis
- Rule-Based Detection Engine
- Suspicious Keyword Identification
- HTTP/HTTPS Validation
- URL Length Analysis
- Multiple Subdomain Detection
- URL Shortener Detection
- IP Address Detection
- Risk Score Calculation
- Security Recommendations
- Command Line Interface (CLI)

---

## Technologies Used

- Python 3.x
- Regular Expressions (re)
- urllib.parse
- ipaddress

---

## Project Structure

```
Phishing-Detection-System/

│── phishing_detector.py
│── README.md
│── requirements.txt
└── sample_output.txt
```

---

## Installation

Run the application using:

```
python phishing_detector.py
```

---

## Detection Criteria

### URL Analysis

The application checks for:

- HTTP instead of HTTPS
- Long URLs
- Multiple Subdomains
- Hyphenated Domains
- Suspicious Keywords
- IP Address Usage
- URL Shorteners

### Email Analysis

The application detects:

- Urgent Messages
- Fake Verification Requests
- Password Reset Scams
- Banking Keywords
- Lottery or Prize Messages
- Click Here Links
- Social Engineering Phrases

---

## Risk Classification

| Risk Score | Classification |
|----------------|----------------|
| 0 - 2 | SAFE |
| 3 - 5 | MEDIUM RISK |
| 6+ | SUSPICIOUS |

---

## Learning Outcomes

- Phishing Detection Fundamentals
- URL Security Analysis
- Email Security Awareness
- Social Engineering Detection
- Rule-Based Threat Analysis
- Python Programming

---

## Future Enhancements

- Machine Learning Detection
- Domain Reputation Lookup
- Blacklist API Integration
- HTML Report Generation
- GUI Version
- Browser Extension Support

---

## Disclaimer

This project is developed for educational purposes and cybersecurity awareness. The detection engine uses rule-based analysis and should not be considered a replacement for enterprise security solutions.

---

## Author

Perarasu S

Cybersecurity Student

InCode Vision Cybersecurity Internship

2026