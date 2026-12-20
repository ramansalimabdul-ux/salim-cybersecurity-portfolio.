# Cybersecurity Practical Portfolio

A developing portfolio of practical work completed during and after MSc Cybersecurity study. The projects are written to show the task, commands used, observed results, troubleshooting and the limits of the available evidence.

## Projects

### 1. Digital Forensics — Initial Disk-Image Examination
An introductory examination of a supplied disk image using The Sleuth Kit tools `mmls` and `fls`.

- [Project overview](project-1-digital-forensics/README.md)
- [Methodology and interpretation](project-1-digital-forensics/METHODOLOGY.md)

### 2. Linux Command-Line and Bash Scripting Fundamentals
An introductory Linux practical covering shell navigation, an interactive Bash script, permissions and troubleshooting.

- [Project overview](project-2-bash-linux-fundamentals/README.md)
- [Cleaned-up script example](project-2-bash-linux-fundamentals/welcomeScript.sh)
- [Script explanation](project-2-bash-linux-fundamentals/EXPLANATION.md)

### 3. First-line IT Support — Windows Account Lockout
A simulated help-desk incident covering Jira triage, Active Directory recovery, and authentication verification.

- [Case write-up and evidence](case-01-account-lockout/README.md)

### 4. First-line IT Support — New Starter Onboarding
A lab service request covering Active Directory account provisioning, direct role group membership, and Jira closure.

- [Case write-up and evidence](case-02-new-starter-onboarding/README.md)

### 5. First-line IT Support — Employee Offboarding
A lab service request covering approved account disablement, group access removal, Windows Security log verification, and Jira closure.

- [Case write-up and evidence](case-03-employee-offboarding/README.md)

### 6. OT Security — Modbus TCP Traffic Analysis
A guided offline Wireshark investigation of a supplied packet capture, examining register reads, request/response pairing, periodic polling and potential deviations.

- [Case study, findings and evidence](project-6-ot-modbus-analysis/README.md)
- [Polling graph](project-6-ot-modbus-analysis/evidence/modbus-polling-graph.webp)
- [Exported traffic data](project-6-ot-modbus-analysis/evidence/modbus-polling-data.csv)

### 7. OT Security — Network Anomaly Detection and Traffic Investigation
A comparative offline investigation of normal and labelled attack traffic from the Zero-SWARM research dataset. Includes conversation analysis, traffic-rate comparison, TCP flag isolation and a scoped assessment of possible operational impact.

- [Investigation report and evidence](project-7-ot-network-anomaly/README.md)

### 8. OT Security — Incident Triage and Escalation Assessment
A simulated Jira Service Management incident linking network evidence to provisional severity, ownership, investigation status and escalation criteria.

- [Incident triage case study](project-8-ot-incident-triage/README.md)

## Evidence and integrity

The write-ups distinguish between:
- what is directly visible in the original coursework screenshots;
- a cleaned-up teaching example created to explain the demonstrated script behaviour;
- further work that has not yet been completed.

Original coursework files are retained separately. Public-facing evidence is being reviewed for usernames, local paths, network identifiers and other information that should not be disclosed.

## Current scope

These are introductory learning exercises. They do not claim a complete forensic investigation, verified hash analysis, deleted-file recovery, advanced Bash automation, professional SOC experience or an authorised external penetration test.

## About

This repository is being prepared as supporting evidence for entry-level and graduate cybersecurity opportunities. It contains selected public-facing learning exercises; these are not claims of production OT or SOC experience.
