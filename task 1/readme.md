# Basic Vulnerability Scanner

## Overview

Basic Vulnerability Scanner is a Python-based cybersecurity tool developed for educational and defensive security purposes. The application performs fundamental security checks on an authorized website or locally hosted application by identifying common network and web security issues.

The scanner analyzes common TCP ports, verifies the presence of essential HTTP security headers, detects exposed server information, and generates a detailed vulnerability report with security recommendations.

---

## Features

* Common TCP port scanning
* HTTP security header analysis
* Server information detection
* Automatic vulnerability report generation
* Command-line interface
* Lightweight and easy to use
* Designed for educational cybersecurity projects

---

## Technology Stack

| Technology | Purpose                     |
| ---------- | --------------------------- |
| Python 3   | Programming Language        |
| socket     | TCP Port Scanning           |
| requests   | HTTP Request Handling       |
| datetime   | Report Timestamp Generation |

---

## Project Structure

```text
Basic-Vulnerability-Scanner/
│
├── scanner.py
├── requirements.txt
├── README.md
└── scan_report.txt
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/basic-vulnerability-scanner.git
```

### 2. Navigate to the Project Directory

```bash
cd basic-vulnerability-scanner
```

### 3. Install Required Packages

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application using:

```bash
python scanner.py
```

When prompted, enter an authorized target URL.

Example:

```text
Enter URL:
http://127.0.0.1:5000
```

or

```text
http://localhost:8000
```

---

## Functionalities

### 1. Port Scanning

The scanner checks a predefined list of commonly used ports and reports whether they are open or closed.

**Ports Checked**

* 21 – FTP
* 22 – SSH
* 23 – Telnet
* 25 – SMTP
* 53 – DNS
* 80 – HTTP
* 110 – POP3
* 143 – IMAP
* 443 – HTTPS
* 3306 – MySQL
* 8080 – HTTP Alternate

---

### 2. Security Header Analysis

The tool verifies the presence of important HTTP security headers.

Headers Checked:

* Strict-Transport-Security
* Content-Security-Policy
* X-Frame-Options
* X-Content-Type-Options
* Referrer-Policy

Missing headers are identified and security recommendations are provided.

---

### 3. Server Detection

The scanner retrieves publicly exposed server information from HTTP response headers and displays it for security assessment.

---

### 4. Report Generation

After the scan completes, a detailed report is automatically generated in:

```text
scan_report.txt
```

The report includes:

* Target Information
* Port Scan Results
* Security Header Analysis
* Server Information
* Security Recommendations

---

## Sample Output

```text
============================================================
BASIC VULNERABILITY SCANNER
============================================================

Target:
http://127.0.0.1:5000

Port Scan

80 (HTTP)      OPEN
443 (HTTPS)    CLOSED
22 (SSH)       CLOSED

Security Headers

X-Frame-Options             Present
Content-Security-Policy     Missing
Referrer-Policy             Missing

Server

Werkzeug/3.1.3 Python/3.12

Recommendations

- Add missing security headers
- Update server software regularly
- Close unnecessary open ports

Report saved as scan_report.txt
```

---

## Learning Outcomes

This project demonstrates practical understanding of:

* Basic Network Security
* TCP Port Scanning
* HTTP Protocol Analysis
* Security Header Validation
* Vulnerability Assessment Fundamentals
* Python Programming for Cybersecurity

---

## Limitations

* Performs only basic security checks
* Scans a limited set of common ports
* Does not exploit vulnerabilities
* Does not perform penetration testing
* Does not integrate with CVE databases
* Intended for educational and authorized testing only

---

## Future Enhancements

* Multi-threaded port scanning
* HTML and PDF report generation
* Risk score calculation
* CVE database integration
* GUI dashboard
* Export results in JSON format
* Custom port range scanning

---

## Disclaimer

This project is developed solely for educational purposes and authorized security assessments. Users must only scan systems, applications, or websites that they own or have explicit permission to test. The author is not responsible for any misuse or unauthorized use of this software.

---

## Author

**Perarasu S**

Cybersecurity Student

InCode Vision Internship Project

2026
