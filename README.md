# Salim — Cybersecurity & IT Support Portfolio

MSc Cybersecurity graduate (Merit), University of Worcester. This portfolio documents practical work in network security, incident triage, identity and access management, Linux and digital forensics. Each case explains the task, the evidence, the outcome and the limits of the investigation.

**Focus:** Junior SOC Analyst · Cybersecurity Analyst · First-line IT Support

## Featured investigations

| Project | What it demonstrates | Outcome |
| --- | --- | --- |
| [9 · Active Directory and Windows Server operations](project-9-active-directory/README.md) | Access reviews, PowerShell monitoring, file recovery | Verified 84 file operations and recovered eight files with their permissions intact |
| [7 · OT network anomaly detection](project-7-ot-network-anomaly/README.md) | Wireshark, comparative traffic analysis, service-specific filtering and evidence interpretation | Identified 255 TCP-analysis-flagged packets associated with port 8080; assessed alternative explanations and limits |
| [8 · OT incident triage and escalation](project-8-ot-incident-triage/README.md) | Jira Service Management, incident ownership, provisional priority and escalation assessment | Lab ticket ITSL-4 recorded and moved to Work in progress |
| [6 · Modbus TCP traffic analysis](project-6-ot-modbus-analysis/README.md) | Industrial protocol inspection, request/response matching, baseline analysis | Identified eight recurring polling bursts approximately two seconds apart |

## Project directory

### Security operations and OT security

| No. | Case study | Tools |
| --- | --- | --- |
| 6 | [Modbus TCP traffic analysis](project-6-ot-modbus-analysis/README.md) | Wireshark, Modbus TCP, CSV |
| 7 | [Network anomaly detection and traffic investigation](project-7-ot-network-anomaly/README.md) | Wireshark, Zero-SWARM dataset, CSV |
| 8 | [Incident triage and escalation assessment](project-8-ot-incident-triage/README.md) | Jira Service Management, Wireshark evidence |
| 10 | [Investigating suspicious Linux SSH sign-ins](project-10-defender-ssh-hunt/README.md) | Microsoft Defender XDR, KQL, Python |

### IT support and identity management

| No. | Case study | Tools |
| --- | --- | --- |
| 9 | [Windows Server lab · Phases 1–9](project-9-active-directory/README.md) | Hyper-V, Active Directory, Group Policy, PowerShell |
| 3 | [Windows account lockout](case-01-account-lockout/README.md) | Active Directory, Windows Security logs, Jira |
| 4 | [New starter onboarding](case-02-new-starter-onboarding/README.md) | Active Directory, security group membership, Jira |
| 5 | [Employee offboarding](case-03-employee-offboarding/README.md) | Active Directory, Windows Security logs, Jira |

### Cybersecurity fundamentals

| No. | Case study | Supporting material |
| --- | --- | --- |
| 1 | [Initial disk-image examination](project-1-digital-forensics/README.md) | [Forensic methodology](project-1-digital-forensics/METHODOLOGY.md) |
| 2 | [Linux command-line and Bash scripting](project-2-bash-linux-fundamentals/README.md) | [Script example](project-2-bash-linux-fundamentals/welcomeScript.sh) · [Script explanation](project-2-bash-linux-fundamentals/EXPLANATION.md) |

## Selected technical evidence

- [Windows Server lab walkthrough · PDF](project-9-active-directory/Salim-Lab.pdf)
- [Modbus polling graph](project-6-ot-modbus-analysis/evidence/modbus-polling-graph.webp) and [CSV export](project-6-ot-modbus-analysis/evidence/modbus-polling-data.csv)
- [Normal traffic graph](project-7-ot-network-anomaly/evidence/normal-traffic.webp) and [abnormal traffic graph](project-7-ot-network-anomaly/evidence/abnormal-traffic.webp)
- [TCP analysis flags isolated to port 8080](project-7-ot-network-anomaly/evidence/tcp-flags-port-8080.png)
- [Windows account recovery audit trail](case-01-account-lockout/windows-security-timeline.jpg)
- [Bash execution evidence](project-2-bash-linux-fundamentals/evidence/bash-successful-execution-redacted.png)
- [Sanitised Jira incident record](project-8-ot-incident-triage/evidence/jira-incident-triage-redacted.webp)

## Evidence and scope

The projects comprise reconstructed coursework, guided practical exercises and simulated service-desk incidents. Original screenshots and exported data are distinguished from cleaned-up teaching examples, assisted analysis and proposed follow-up actions. Third-party captures are linked to their publishers rather than redistributed.

Completed lab results are not claims of production SOC, OT or professional incident-response experience. The OT incident remains open because compromise and operational impact have not been established. Private Jira workspace links are not published here.
