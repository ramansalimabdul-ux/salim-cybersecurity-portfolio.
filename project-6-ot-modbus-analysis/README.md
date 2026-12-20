# 06 | OT Security — Modbus TCP Traffic Analysis

[← Portfolio overview](../README.md)

**Date:** 20 December 2026  
**Environment:** Guided, offline packet-analysis lab | Wireshark 5.0.1

## Investigation objective

I wanted to understand how an industrial protocol behaves in a packet capture and learn how to distinguish regular polling from activity that might warrant further investigation. I used a supplied Modbus TCP capture, not a live industrial network.

**Capture:** `Modbus_TCP_multiple_scans.pcap` — [source: Wireshark GitLab issue #7902](https://gitlab.com/wireshark/wireshark/-/work_items/7902). This is third-party sample traffic, not traffic I collected from a production system.

## Key findings

| Observation | Result |
|---|---|
| Total captured packets | 96 |
| Decoded Modbus packets | 64 (66.7%) |
| Transport | TCP; client port 42542, server port 502 |
| IP endpoints | IPv6 loopback (::1 to ::1) |
| Observed function | 03 — Read Holding Registers |
| Traffic pattern | Eight bursts approximately two seconds apart |
| Packets in each burst | 12 total, 8 Modbus |
| Other decoded Modbus function codes | 0 matching packets |
| Modbus exception codes | 0 matching packets |
| Wireshark TCP analysis flags in exported graph | 0 |

## 1. Isolate industrial protocol traffic

I opened the capture, applied the `modbus` display filter and confirmed that 64 of the 96 packets remained visible. Both endpoints were loopback addresses, so the capture reflects local communication rather than observed traffic between separate physical industrial assets.

## 2. Examine a request and response

Frame 1 requested 30 holding registers beginning at reference 0 (addresses 0–29), using transaction ID 197 and function code 3. Frame 2 was the matching response: Wireshark linked it to request frame 1, showed no exception, and reported a 2.533 ms response time. The response contained 60 data bytes, consistent with 30 registers of two bytes each.

![Frame 1: read request](evidence/01-read-request.webp)

![Frame 2: response](evidence/02-read-response.webp)

The register values are visible as unsigned 16-bit integers. Without the equipment register map, I cannot identify what physical measurements or settings they represent.

## 3. Identify the polling pattern

I compared request frames and predicted that frame 7 would begin at address 90 after the first two contiguous requests. Inspection confirmed this.

| Frame | Approx. time (s) | Starting address | Registers requested | Address range |
|---|---:|---:|---:|---|
| 1 | 0.000 | 0 | 30 | 0–29 |
| 4 | 0.046 | 30 | 60 | 30–89 |
| 7 | 0.093 | 90 | 60 | 90–149 |
| 13 | 1.999 | 0 | 30 | 0–29 |

Frame 13 returned to address 0 rather than continuing to new addresses. Together with the later timing observations, this supported the hypothesis of periodic polling of a recurring set of registers.

![Frame 13: cycle restarts](evidence/03-polling-cycle-restart.webp)

## 4. Check for deviations and exception responses

| Display filter | Purpose | Result |
|---|---|---|
| `modbus` | Isolate decoded Modbus traffic | 64 packets |
| `modbus && modbus.func_code != 3` | Look for decoded function codes other than Read Holding Registers | 0 packets |
| `modbus.exception_code` | Look for Modbus exception codes | 0 packets |

![No other function codes displayed](evidence/04-other-function-codes.webp)

![No Modbus exception codes displayed](evidence/05-exception-filter.webp)

These checks did not reveal write requests or exception responses within the decoded sample. This does not establish that the traffic was authorised.

## 5. Visualise and check traffic volume

I used Statistics → I/O Graphs in Wireshark, changed the interval to 100 ms, and exported the graph and underlying data. The yellow trace represents filtered Modbus traffic; the grey trace represents all packets.

![Wireshark polling graph at 100 ms intervals](evidence/modbus-polling-graph.webp)

The [original CSV export](evidence/modbus-polling-data.csv) contains 142 time bins (0.0–14.1 seconds). An assisted verification of the CSV totals found eight separated groups of non-zero traffic:

| Burst | First nonzero bin (s) | Total packets | Modbus packets |
|---|---:|---:|---:|
| 1 | 0.0 | 12 | 8 |
| 2 | 1.9 | 12 | 8 |
| 3 | 3.9 | 12 | 8 |
| 4 | 5.9 | 12 | 8 |
| 5 | 7.9 | 12 | 8 |
| 6 | 9.9 | 12 | 8 |
| 7 | 11.9 | 12 | 8 |
| 8 | 13.9 | 12 | 8 |

The bin start times are rounded down to the start of each 100 ms interval, not exact request timestamps. Each burst carries the same packet count. The graph's TCP Errors series (filter `tcp.analysis.flags`) sums to zero; this is not a general guarantee of network or application health.

## Analyst assessment

The observed traffic is consistent with automated read-only polling at approximately two-second intervals. I found no decoded write operations, other function codes or Modbus exception responses in this sample. I would treat the pattern as a candidate baseline, not proof that the activity is benign or approved.

In a real OT environment, a significant change in polling frequency, unexpected function codes, new communication pairs or recurring exceptions would warrant investigation. I would compare against known asset roles, authorised communications and operational changes, and coordinate with the responsible engineering team before recommending any intervention. Unnecessary disruption to an industrial process can itself be a safety concern.

## Scope and limitations

- This was a short, guided offline learning exercise on a third-party capture.
- I performed the Wireshark filtering, frame inspection, graph configuration and export with step-by-step guidance. The CSV totals were checked with assistance.
- Loopback traffic does not identify a real PLC, HMI or physical process. The actual register meanings and authorisation status are unknown.
- The sample cannot establish that no attack occurred outside its observation window.
- This project does not claim professional OT monitoring, production incident response or active testing of industrial equipment.

## Evidence

The linked screenshots and graph are from my actual Wireshark session. The CSV is the exported graph data. The third-party packet capture is referenced at its source rather than redistributed here.

**Related project:** [07 | OT network anomaly detection](../project-7-ot-network-anomaly/README.md).

## Supplementary evidence

Additional Wireshark screenshots are linked below to preserve the investigation record without repeating the main analysis. The capture contains loopback sample traffic.

| Evidence | What it shows |
| --- | --- |
| [Reference 30 request](evidence/06-request-address-30.webp) | Starting address and word count for the second read |
| [Reference 90 request](evidence/07-request-address-90.webp) | Next contiguous register range |
| [Response starting at register 150](evidence/08-response-registers-150.webp) | Register values and response byte count |
| [Function-code exclusion check](evidence/09-function-code-5-exclusion.webp) | Preliminary filter excluding function 5; not sufficient alone to rule out writes |
| [Modbus packet overview](evidence/10-modbus-filter-overview.webp) | Decoded queries and responses |
| [One-second I/O graph](evidence/11-io-graph-one-second.webp) | Recurring traffic bursts |
| [100 ms I/O graph settings](evidence/12-io-graph-100ms-settings.webp) | Finer timing resolution used for the published export |
