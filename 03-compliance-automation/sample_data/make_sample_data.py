#!/usr/bin/env python3
"""Generate SYNTHETIC scanner exports for demonstrating vuln_to_poam.py.

Hosts, IPs, and findings are invented for a simulated environment modeled on the
capstone's legacy-infrastructure findings. Plugin IDs are illustrative only.
Run:  python sample_data/make_sample_data.py
"""
import csv
from pathlib import Path

HERE = Path(__file__).parent

NESSUS_HEADER = ["Plugin ID", "CVE", "CVSS v2.0 Base Score", "Risk", "Host", "Protocol", "Port",
                 "Name", "Synopsis", "Description", "Solution", "CVSS v3.0 Base Score"]
OPENVAS_HEADER = ["IP", "Hostname", "Port", "Port Protocol", "CVSS", "Severity", "NVT Name",
                  "Summary", "Solution", "NVT OID", "CVEs"]

# (plugin, cve, v2, risk, protocol, port, name, synopsis, description, solution, v3, [hosts])
NESSUS_ROWS = [
    ("108797", "", "10.0", "Critical", "tcp", "0",
     "Unsupported Windows Operating System (Windows Server 2008 R2)",
     "The remote OS is no longer supported.",
     "Windows Server 2008 R2 reached end-of-life in January 2020 and receives no security updates.",
     "Upgrade to a supported version of Windows Server or migrate the workload.", "10.0",
     ["10.20.1.11", "10.20.1.12", "10.20.1.13"]),
    ("33850", "", "10.0", "Critical", "tcp", "0",
     "Unix Operating System Unsupported Version Detection (CentOS 6)",
     "The remote OS is no longer supported.",
     "CentOS 6 reached end-of-life in November 2020 and no longer receives security updates.",
     "Upgrade to a supported operating system.", "10.0",
     ["10.20.2.21", "10.20.2.22"]),
    ("125313", "CVE-2019-0708", "10.0", "Critical", "tcp", "3389",
     "Microsoft RDP RCE (CVE-2019-0708) (BlueKeep)",
     "The remote host is affected by a remote code execution vulnerability.",
     "A remote code execution vulnerability exists in Remote Desktop Services (CVE-2019-0708).",
     "Apply the Microsoft security update for CVE-2019-0708 and enable Network Level Authentication.",
     "9.8", ["10.20.1.11", "10.20.1.12"]),
    ("97833", "CVE-2017-0143", "9.3", "High", "tcp", "445",
     "MS17-010: Security Update for Microsoft Windows SMB Server (EternalBlue)",
     "The remote Windows host is affected by multiple vulnerabilities.",
     "Remote code execution in SMBv1 (CVE-2017-0143). Missing security update MS17-010.",
     "Apply MS17-010 and disable SMBv1.", "8.1", ["10.20.1.11", "10.20.1.13"]),
    ("11", "", "10.0", "Critical", "tcp", "21",
     "FTP Server Default Password",
     "The remote FTP server uses a default password.",
     "The FTP service accepts a default credential, allowing unauthenticated administrative access.",
     "Change the default password and disable FTP in favor of SFTP.", "9.8", ["10.20.3.31"]),
    ("42263", "", "5.8", "Medium", "tcp", "23",
     "Unencrypted Telnet Server",
     "The remote Telnet server transmits traffic in cleartext.",
     "Telnet sends credentials and data unencrypted and can be sniffed.",
     "Disable Telnet and use SSH instead.", "6.5", ["10.20.3.31", "10.20.3.32"]),
    ("104743", "", "4.3", "Medium", "tcp", "443",
     "TLS Version 1.0 Protocol Detection",
     "The remote service accepts connections encrypted using TLS 1.0.",
     "TLS 1.0 has known weaknesses. Policy requires TLS 1.2 or higher.",
     "Disable TLS 1.0 and 1.1 and enable TLS 1.2 or higher.", "6.5",
     ["10.20.4.41", "10.20.4.42", "10.20.4.43"]),
    ("15901", "", "5.0", "Medium", "tcp", "443",
     "SSL Certificate Expiry",
     "The remote server's SSL certificate has already expired.",
     "The SSL certificate on this service expired and should be replaced.",
     "Purchase or generate a new SSL certificate.", "5.3", ["10.20.4.41"]),
    ("57608", "", "5.0", "Medium", "tcp", "445",
     "SMB Signing not required",
     "Signing is not required on the remote SMB server.",
     "Unsigned SMB sessions allow man-in-the-middle attacks.",
     "Enforce message signing in the host configuration.", "5.3",
     ["10.20.1.11", "10.20.1.12", "10.20.1.13", "10.20.5.51"]),
    ("10815", "", "2.6", "Low", "tcp", "80",
     "Web Server Generic XSS",
     "The remote web server is prone to cross-site scripting.",
     "The web server does not sanitize input in an error page.",
     "Contact the vendor for a patch or filter the affected input.", "3.7", ["10.20.4.42"]),
    ("10114", "", "0.0", "None", "tcp", "0",
     "ICMP Timestamp Request Remote Date Disclosure",
     "It is possible to determine the remote system time.", "Informational finding.",
     "Filter ICMP timestamp requests.", "0.0", ["10.20.5.51"]),
]

# (ip, hostname, port, proto, cvss, severity, name, summary, solution, oid, cves)
OPENVAS_ROWS = [
    ("10.20.1.11", "dc-legacy-01", "445", "tcp", "8.1", "High",
     "Microsoft Windows SMB Server Multiple Vulnerabilities (EternalBlue)",
     "Remote code execution via SMBv1 (CVE-2017-0143). Missing security update MS17-010.",
     "Apply the vendor security update.", "1.3.6.1.4.1.25623.1.0.810676", "CVE-2017-0143"),
    ("10.20.5.51", "file-srv-01", "445", "tcp", "8.1", "High",
     "Microsoft Windows SMB Server Multiple Vulnerabilities (EternalBlue)",
     "Remote code execution via SMBv1 (CVE-2017-0143). Missing security update MS17-010.",
     "Apply the vendor security update.", "1.3.6.1.4.1.25623.1.0.810676", "CVE-2017-0143"),
    ("10.20.2.21", "app-legacy-01", "22", "tcp", "7.5", "High",
     "OpenSSH Multiple Vulnerabilities, security update missing",
     "The installed OpenSSH version has known flaws (CVE-2016-0777). Patch available.",
     "Update OpenSSH to a supported version.", "1.3.6.1.4.1.25623.1.0.806060", "CVE-2016-0777"),
    ("10.20.3.31", "ftp-01", "21", "tcp", "7.5", "High",
     "FTP Unencrypted Cleartext Login",
     "The remote FTP server allows cleartext logins over an unencrypted connection.",
     "Enable FTPS or SFTP and disable cleartext FTP.", "1.3.6.1.4.1.25623.1.0.108528", ""),
    ("10.20.4.43", "web-03", "443", "tcp", "5.0", "Medium",
     "SSL/TLS: Deprecated TLSv1.0 and TLSv1.1 Protocol Detection",
     "The service supports deprecated TLS 1.0 and 1.1 cipher suites.",
     "Disable TLS 1.0 and 1.1.", "1.3.6.1.4.1.25623.1.0.117274", ""),
    ("10.20.6.61", "ws-fin-22", "3389", "tcp", "5.3", "Medium",
     "Remote Desktop exposed without Network Level Authentication",
     "RDP is open and NLA is not enforced, increasing brute-force exposure.",
     "Enable NLA and restrict RDP to the VPN.", "1.3.6.1.4.1.25623.1.0.902658", ""),
    ("10.20.6.62", "ws-fin-23", "0", "tcp", "2.1", "Low",
     "TCP Timestamps Information Disclosure",
     "The host implements TCP timestamps, allowing uptime estimation.",
     "Disable TCP timestamps if not required.", "1.3.6.1.4.1.25623.1.0.80091", ""),
]


def write(path, header, rows):
    with open(path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(header)
        w.writerows(rows)


def main():
    nessus = []
    for (pid, cve, v2, risk, proto, port, name, syn, desc, sol, v3, hosts) in NESSUS_ROWS:
        for h in hosts:
            nessus.append([pid, cve, v2, risk, h, proto, port, name, syn, desc, sol, v3])
    write(HERE / "nessus_sample.csv", NESSUS_HEADER, nessus)
    write(HERE / "openvas_sample.csv", OPENVAS_HEADER, OPENVAS_ROWS)
    print(f"nessus_sample.csv: {len(nessus)} rows | openvas_sample.csv: {len(OPENVAS_ROWS)} rows")


if __name__ == "__main__":
    main()
