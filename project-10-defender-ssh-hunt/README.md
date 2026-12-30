# Project 10 | Investigating suspicious Linux SSH sign-ins

**Cyber Range lab · Microsoft Defender XDR · Kusto Query Language (KQL)**

## Investigation question

Did repeated failed sign-ins lead to a successful remote session, and could that session be linked to a suspicious program?

**Assessment — suspected compromise of one monitored Linux endpoint.** The records confirmed privileged access and program execution. They did not prove that either remote session launched the program.

## What the records showed

| Evidence | Interpretation |
| --- | --- |
| 14 failed sign-ins followed by two successful root sign-ins from the same source | Two distinct logon IDs appeared five seconds apart. Both sessions warranted review. |
| A flagged file hash appeared in process records | The program ran. Two hostnames resolved to one device ID in the 30-day review. |
| Three attempts to enable a systemd service | The process attempted to make a service persistent. The available records did not confirm the service was enabled or started. |

## How the query worked

The hunt grouped at least ten failures in a fixed 15-minute window. It then looked for a success within 30 minutes after the final failure, matching the device, account, source address and logon type.

![Sanitised correlation step in Microsoft Defender Advanced Hunting](assets/correlation.png)

This excerpt uses a previously defined table of failure bursts. It is only the matching step. Fixed windows can miss failures split across a boundary. A useful follow-up test would compare this approach with a rolling window and check for legitimate retries.

## Following the evidence

I checked both logon IDs and traced the parent processes. Neither path established who launched the program. I then searched for the same SHA-256 file fingerprint across file and process records to confirm execution and count affected devices. The flagged program issued three service status checks and three requests to enable the service. A request alone cannot establish the result.

## Escalation and evidence limits

Escalate for review of privileged access and suspicious execution. Obtain the host authentication records, audit trail and systemd journal to identify the parent process and check the service outcome. The connected Syslog table returned no records in the relevant period, so the investigation could not resolve those questions.

This case documents a training investigation in Defender Advanced Hunting. It makes no claim of deploying a Microsoft Sentinel detection rule. Original host identifiers, public IP addresses and raw telemetry are excluded.

## Reproduce the reasoning

[Open the reconstructed KQL hunt](hunt.kql) · [Read the independent Python tests](test_logic.py)

The new query reconstructs the matching logic from the saved excerpt. It returns candidate remote sign-ins across protocols. Confirm SSH separately using the host and process records. Multiple failure windows may match one success, so review distinct logon IDs before counting sessions. Check approved maintenance and user retries before escalating.

Run `python test_logic.py` with Python 3 to check the time and identity comparisons on fictional events. The local tests do not execute KQL or validate the schema in a live Defender workspace. The boundary test reproduces a missed detection when ten failures straddle two fixed windows.

~~~text
PASS two distinct successes
PASS below threshold
PASS inclusive 30 minute limit
PASS one second late
PASS same instant or earlier
PASS known blind spot across a window boundary
PASS different device
PASS different account
PASS different source
PASS different logon type
~~~
