import socket
import requests
from datetime import datetime

# -----------------------------
# Configuration
# -----------------------------

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "TELNET",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    8080: "HTTP-ALT"
}

SECURITY_HEADERS = [
    "Strict-Transport-Security",
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy"
]


# -----------------------------
# Port Scanner
# -----------------------------

def scan_ports(host):

    print("\n[*] Scanning Common Ports...\n")

    results = []

    for port, service in COMMON_PORTS.items():

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)

        result = sock.connect_ex((host, port))

        if result == 0:
            status = "OPEN"
        else:
            status = "CLOSED"

        results.append((port, service, status))

        print(f"{port:<6} {service:<12} {status}")

        sock.close()

    return results


# -----------------------------
# Security Header Checker
# -----------------------------

def check_headers(url):

    print("\n[*] Checking Security Headers...\n")

    findings = []

    try:

        response = requests.get(url, timeout=5)

        for header in SECURITY_HEADERS:

            if header in response.headers:
                findings.append((header, "Present"))
                print(f"[+] {header}")

            else:
                findings.append((header, "Missing"))
                print(f"[-] {header}")

    except Exception as e:
        print("Unable to retrieve headers.")
        print(e)

    return findings


# -----------------------------
# Server Information
# -----------------------------

def detect_server(url):

    print("\n[*] Detecting Server Information...\n")

    try:

        response = requests.get(url, timeout=5)

        server = response.headers.get("Server", "Unknown")

        print("Server:", server)

        return server

    except Exception:

        return "Unknown"


# -----------------------------
# Report Generator
# -----------------------------

def generate_report(url, ports, headers, server):

    report = []

    report.append("=" * 60)
    report.append("BASIC VULNERABILITY SCAN REPORT")
    report.append("=" * 60)

    report.append(f"Target : {url}")
    report.append(f"Date   : {datetime.now()}")

    report.append("\nOPEN PORT ANALYSIS")

    for port, service, status in ports:

        report.append(
            f"Port {port:<5} ({service:<10}) : {status}"
        )

    report.append("\nSECURITY HEADERS")

    for header, state in headers:

        report.append(f"{header:<35} : {state}")

    report.append("\nSERVER INFORMATION")

    report.append(server)

    report.append("\nRECOMMENDATIONS")

    for header, state in headers:

        if state == "Missing":

            report.append(
                f"- Add security header: {header}"
            )

    if server != "Unknown":

        report.append(
            "- Verify server software is updated to the latest supported version."
        )

    report.append(
        "- Close unnecessary open ports."
    )

    report.append(
        "- Enable HTTPS and secure configuration where applicable."
    )

    report.append("=" * 60)

    with open("scan_report.txt", "w") as file:

        file.write("\n".join(report))

    print("\n[+] Report saved as scan_report.txt")


# -----------------------------
# Main
# -----------------------------

def main():

    print("=" * 60)
    print(" BASIC VULNERABILITY SCANNER ")
    print("=" * 60)

    url = input("\nEnter URL (Example: http://127.0.0.1:5000): ")

    host = url.replace("http://", "").replace("https://", "").split("/")[0]

    if ":" in host:
        host = host.split(":")[0]

    ports = scan_ports(host)

    headers = check_headers(url)

    server = detect_server(url)

    generate_report(
        url,
        ports,
        headers,
        server
    )

    print("\nScan Completed Successfully.")


if __name__ == "__main__":
    main()