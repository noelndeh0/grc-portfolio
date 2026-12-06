# Incident Response: Cryptojacking Containment

**Tools:** Wazuh Security Information and Event Management (SIEM), pfSense firewall, Windows Task Manager, Windows Defender
**Frameworks:** MITRE ATT&CK, National Institute of Standards and Technology (NIST) Special Publication (SP) 800-61 (incident handling lifecycle)

## Summary
A SIEM investigation in a lab environment identified a Windows host running a cryptocurrency miner. I traced the malicious outbound traffic, removed the miner, restored endpoint protection, and blocked the port at the firewall.

## Timeline and findings

| Phase | Action | Result |
| --- | --- | --- |
| Detection | Reviewed Wazuh dashboard alerts | Compromised host identified: 10.10.20.10 |
| Analysis | Searched for malicious traffic in Wazuh | Outbound Transmission Control Protocol (TCP) destination port 3333 (commonly used by mining pools) |
| Analysis | Checked host performance in Task Manager | `XMRig miner` process driving the highest Central Processing Unit (CPU) use |
| Analysis | Opened Virus & threat protection | Defender degraded: "Threat service has stopped. Restart it now." |
| Containment | Added a firewall rule blocking outbound TCP 3333 | Rule confirmed in the Demilitarized Zone (DMZ) rule set |
| Eradication | Removed the miner and re-enabled Windows Defender | CPU use fell from 99% to 23% |
| Post-incident | Wrote the incident report | Lessons learned and recommendations documented |

## MITRE ATT&CK mapping

| Technique | Identifier (ID) | Evidence |
| --- | --- | --- |
| Resource Hijacking | T1496 | XMRig mining consumed host CPU |
| Impair Defenses: Disable or Modify Tools | T1562.001 | Windows Defender threat service stopped |

## Recommendations
1. Alert on outbound connections to known mining-pool ports and domains.
2. Alert when endpoint protection services stop (tamper detection).
3. Default-deny egress rules, with allow-listed destinations by business need.
4. Baseline CPU use per host to catch resource hijacking sooner.

Control mapping: SI-4 (system monitoring), IR-4 (incident handling), SC-7 (boundary protection), SI-3 (malicious code protection).
