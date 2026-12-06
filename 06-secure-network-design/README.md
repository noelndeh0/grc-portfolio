# Secure Network Design for a Company Merger

**Scenario (simulated):** Merge the networks of two companies while reducing risk and cost. Tools: Cisco Packet Tracer, Visio, Azure.

## Problems identified

| Company | Problem | Risk |
| --- | --- | --- |
| A | Open ports 21-90 and 3389 (FTP, Telnet, SMTP, DNS, HTTP, RDP) | Large attack surface; brute force, sniffing, man-in-the-middle |
| A | 8-character passwords; no regular changes; unused accounts not removed | Brute force; access by former employees |
| A | End-of-life Cisco 7600 router and Cisco 3750X switches | No security updates |
| B | No Multi-Factor Authentication (MFA); all users have local administrator rights | Credential theft and immediate privilege escalation |
| B | End-of-life Windows XP and Windows 7 workstations; unsecured Java RMI/dRuby services | Unpatchable systems and remote code execution |
| B | No dedicated security staff | Risk carried into the merged company |

## Design decisions
- **Defense in depth:** segmented network, firewalls on every boundary, MFA, endpoint protection.
- **Least privilege:** role-based access, removal of local administrator rights, account lifecycle controls.
- **Cost control:** repurpose good hardware (Sophos XG firewalls, Aruba switches and access points); replace only end-of-life routers and switches with Cisco ISR 4331 routers; upgrade outdated workstations.
- **Cloud migration:** move servers to Azure for scalability and redundancy and to retire end-of-life server platforms.
- **Compliance:** mapped to Payment Card Industry Data Security Standard (PCI DSS) and General Data Protection Regulation (GDPR) (the global company must remain compliant with GDPR).

Control mapping: SC-7 (boundary protection), CM-7 (least functionality), AC-6 (least privilege), IA-2 (MFA), SA-22 (unsupported components).
