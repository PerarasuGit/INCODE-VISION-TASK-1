"""
==============================================================
                PHISHING DETECTION SYSTEM
--------------------------------------------------------------
Author      : Perarasu S
Project     : InCode Vision Cybersecurity Internship
Description : URL & Email Phishing Detection System
Version     : 1.0
==============================================================
"""

import re
import ipaddress
from urllib.parse import urlparse

# ----------------------------------------------------------
# Suspicious Keywords
# ----------------------------------------------------------

PHISHING_KEYWORDS = [
    "login",
    "verify",
    "account",
    "update",
    "secure",
    "bank",
    "payment",
    "wallet",
    "confirm",
    "password",
    "click here",
    "urgent",
    "lottery",
    "winner",
    "free",
    "gift",
    "reset"
]

SHORTENERS = [
    "bit.ly",
    "tinyurl.com",
    "goo.gl",
    "t.co",
    "is.gd",
    "ow.ly"
]


# ----------------------------------------------------------
# URL Analyzer
# ----------------------------------------------------------

def analyze_url(url):

    score = 0
    findings = []

    parsed = urlparse(url)

    domain = parsed.netloc.lower()

    # HTTPS Check
    if parsed.scheme != "https":
        score += 2
        findings.append("Uses HTTP instead of HTTPS")

    # URL Length
    if len(url) > 75:
        score += 1
        findings.append("Very long URL")

    # @ Symbol
    if "@" in url:
        score += 2
        findings.append("Contains '@' symbol")

    # Multiple Subdomains
    if domain.count(".") >= 3:
        score += 1
        findings.append("Multiple subdomains detected")

    # Hyphen
    if "-" in domain:
        score += 1
        findings.append("Hyphen found in domain")

    # IP Address
    try:
        ipaddress.ip_address(domain)
        score += 3
        findings.append("IP address used instead of domain")
    except:
        pass

    # Shortened URL
    for item in SHORTENERS:
        if item in domain:
            score += 2
            findings.append("Shortened URL service detected")

    # Phishing Keywords
    for word in PHISHING_KEYWORDS:
        if word in url.lower():
            score += 1
            findings.append(f"Keyword detected: {word}")

    return score, findings


# ----------------------------------------------------------
# Email Analyzer
# ----------------------------------------------------------

def analyze_email(text):

    score = 0
    findings = []

    lower = text.lower()

    for keyword in PHISHING_KEYWORDS:

        if keyword in lower:
            score += 1
            findings.append(f"Suspicious keyword: {keyword}")

    if "http://" in lower:
        score += 2
        findings.append("Contains insecure HTTP link")

    if lower.count("!") >= 3:
        score += 1
        findings.append("Excessive exclamation marks")

    if re.search(r"\$\d+", lower):
        score += 1
        findings.append("Money-related content detected")

    if "verify immediately" in lower:
        score += 2
        findings.append("Urgent verification request")

    return score, findings


# ----------------------------------------------------------
# Risk Classification
# ----------------------------------------------------------

def classify(score):

    if score <= 2:
        return "SAFE"

    elif score <= 5:
        return "MEDIUM RISK"

    else:
        return "SUSPICIOUS"


# ----------------------------------------------------------
# Report
# ----------------------------------------------------------

def print_report(target_type, target, score, findings):

    print("\n" + "=" * 60)
    print("            PHISHING DETECTION REPORT")
    print("=" * 60)

    print(f"Input Type      : {target_type}")
    print(f"Risk Score      : {score}")
    print(f"Classification  : {classify(score)}")

    print("\nDetected Indicators")

    if findings:
        for item in findings:
            print(f"✓ {item}")
    else:
        print("No suspicious indicators detected.")

    print("\nRecommendations")

    if classify(score) == "SAFE":
        print("- Continue following safe browsing practices.")
        print("- Verify websites before entering credentials.")

    elif classify(score) == "MEDIUM RISK":
        print("- Verify sender/domain carefully.")
        print("- Do not share sensitive information.")
        print("- Inspect links before clicking.")

    else:
        print("- Do NOT open the website or email links.")
        print("- Never enter passwords or banking details.")
        print("- Verify through the official website.")
        print("- Report the message as phishing.")

    print("=" * 60)


# ----------------------------------------------------------
# Main Menu
# ----------------------------------------------------------

def main():

    print("=" * 60)
    print("         PHISHING DETECTION SYSTEM")
    print("=" * 60)

    print("\n1. Analyze URL")
    print("2. Analyze Email Text")
    print("3. Exit")

    choice = input("\nSelect Option: ")

    if choice == "1":

        url = input("\nEnter URL: ").strip()

        score, findings = analyze_url(url)

        print_report("URL", url, score, findings)

    elif choice == "2":

        email = input("\nPaste Email Content:\n")

        score, findings = analyze_email(email)

        print_report("Email", "User Input", score, findings)

    elif choice == "3":

        print("\nExiting Program...")

    else:

        print("\nInvalid Option")


if __name__ == "__main__":
    main()