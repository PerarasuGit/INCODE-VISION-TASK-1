# Password Strength Checker

## Overview

Password Strength Checker is a Python-based cybersecurity tool designed to evaluate the security level of user passwords based on widely accepted password security standards.

The application analyzes password complexity by checking its length, uppercase letters, lowercase letters, numeric digits, special characters, and common password patterns. Based on the analysis, it classifies the password as **Weak, Medium, or Strong** and provides security recommendations.

---

## Features

* Password length validation
* Uppercase letter detection
* Lowercase letter detection
* Numeric digit detection
* Special character detection
* Common password detection
* Password entropy estimation
* Security score calculation
* Risk level classification
* Detailed security recommendations
* Command-line interface

---

## Technology Stack

* Python 3.x
* Regular Expressions (re module)

---

## Project Structure

Password-Strength-Checker/

├── password_checker.py

├── requirements.txt

├── README.md

└── sample_output.txt

---

## Installation

1. Clone or download the project.

2. Navigate to the project directory.

3. Install the required packages:

pip install -r requirements.txt

4. Run the application:

python password_checker.py

---

## Password Evaluation Criteria

| Security Check            | Status |
| ------------------------- | ------ |
| Minimum Length            | ✔      |
| Uppercase Letters         | ✔      |
| Lowercase Letters         | ✔      |
| Numbers                   | ✔      |
| Special Characters        | ✔      |
| Common Password Detection | ✔      |
| Entropy Estimation        | ✔      |

---

## Password Classification

| Score | Strength |
| ----- | -------- |
| 0 – 3 | Weak     |
| 4 – 6 | Medium   |
| 7     | Strong   |

---

## Learning Outcomes

* Password Security Fundamentals
* Authentication Best Practices
* Regular Expression Usage
* Secure Password Design
* Cybersecurity Risk Assessment
* Python Programming

---

## Future Enhancements

* GUI Version
* Password Generator
* Password History Check
* Dictionary Attack Detection
* Breached Password Database Integration
* Export Report to PDF

---

## Disclaimer

This project is developed strictly for educational purposes and cybersecurity learning. Passwords entered into the application are analyzed locally and are never stored or transmitted.

---

## Author

Perarasu S

InCode Vision Cybersecurity Internship

2026
