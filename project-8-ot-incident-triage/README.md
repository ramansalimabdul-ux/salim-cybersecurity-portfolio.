# 08 | OT Security — Incident Triage and Escalation Assessment

[← Portfolio overview](../README.md)

**Lab case:** ITSL-4 · Incident · Medium priority · Work in progress  
**Date:** 20 December 2026  
**Tools:** Jira Service Management, Wireshark evidence and CSV exports

**Assessment:** Investigate and consult the appropriate team. Compromise and operational impact remain unconfirmed.

## Scenario

Following the [Zero-SWARM packet analysis](../project-7-ot-network-anomaly/README.md), I used a simulated alert to practise the next stage of a security operations workflow: recording the evidence, assessing scope and deciding whether escalation is warranted. No live infrastructure was involved.

## Evidence reviewed

| Metric | Normal capture | Flooding-labelled capture |
|---|---:|---:|
| Total packets | 195,362 | 69,609 |
| Mean packets per 1-second bin | 97.93 | 116.79 |
| TCP conversations | 1 | 497 |
| Packets matching TCP analysis flags | 0 | 255 |

All 255 TCP-analysis-flagged packets in the flooding-labelled capture were associated with port 8080; none matched port 502. The HTTP service showed repeated runtime-log requests and successful responses. No Modbus exception codes were observed in that capture. The captures have different durations and server addresses, so these observations cannot establish causation or prove a compromise.

## Jira record and triage decision

With assistance, the incident was created in a personal IT Support Lab using Jira Service Management's **Report a system problem** request type. The technical findings and evidence links were recorded in the description. The ticket was assigned to the lab analyst and transitioned from **Open** to **Work in progress** using the Investigate workflow.

- Priority and urgency: Medium (provisional).
- Impact: not established; left unset.
- Disposition: investigation continuing, not resolved.
- No production notification, containment, remediation or escalation was performed.

The reasoning was to investigate what caused the alert, find out which assets may be affected, assess how serious the situation is, and document and discuss the findings with the appropriate team before deciding how to proceed.

## Proposed investigation, handover and escalation

| Question | Next investigation step |
|---|---|
| Is the HTTP behaviour expected? | Verify the service purpose and authorised clients with its owner. |
| Is industrial communication affected? | Review request/response timing, service health, controller telemetry and operator reports. |
| Is there evidence of wider compromise? | Correlate application, endpoint and network logs and confirm asset scope. |
| Does the incident require escalation? | Escalate to OT/security incident response for a credible threat, confirmed operational impact, or other urgent risk under the organisation's procedure. |

Maintain the incident record with timestamps, observations and decisions. Avoid unilateral changes to operational systems and preserve evidence before any authorised response.

## What I learned

A traffic anomaly is a starting point for investigation, not proof that an attack succeeded. The value of Jira in this exercise was to make the technical findings actionable: assign ownership, record severity, preserve context and identify the next decision without overstating the evidence.

## Jira evidence

![Sanitised Jira lab incident showing ITSL-4, documented analysis, Medium priority and Work in progress status](evidence/jira-incident-triage-redacted.webp)

*Actual lab ticket captured after refresh. Account names and navigation are masked or cropped. The investigation remains open.*

## Evidence and limitations

- [Packet capture analysis, screenshots and CSV exports](../project-7-ot-network-anomaly/README.md).
- [Port 8080 analysis flags](../project-7-ot-network-anomaly/evidence/tcp-flags-port-8080.png) and [port 502 filter result](../project-7-ot-network-anomaly/evidence/tcp-flags-port-502.webp).
- [Normal traffic CSV](../project-7-ot-network-anomaly/evidence/normal-traffic.csv) and [abnormal traffic CSV](../project-7-ot-network-anomaly/evidence/abnormal-traffic.csv).
- [Public research dataset](https://zenodo.org/records/15082260).
- The ticket key, priority, assignment and status were verified in Jira after saving and refreshing the ticket. The private Jira workspace URL is not published.
- This was a guided learning exercise, not a production incident, and the proposed team discussion and escalation were not carried out.
