# 07 | OT Security — Network Anomaly Detection and Traffic Investigation

[← Portfolio overview](../README.md)

**Date:** 20 December 2026  
**Tools:** Wireshark 5.0.1, exported I/O graph CSVs  
**Scope:** Guided offline analysis of two third-party research captures.

## Objective

In my previous [Modbus TCP project](../project-6-ot-modbus-analysis/README.md), I inspected register reads and a recurring polling cycle. This investigation focuses on comparing a larger normal capture with a labelled abnormal capture, identifying which services account for observed anomalies and distinguishing network-level evidence from physical process impact.

**Dataset:** Lazaridis, G. and Mpatziakas, A. (2025), [Modbus Normal and Malicious Network Traffic](https://zenodo.org/records/15082260), Zenodo. I analysed the supplied `ZeroSWARM Normal data_v2b.pcap` and `[Zero-SWARM] Flooding Attack_v1.pcap` files in Wireshark. The labels are supplied by the dataset; I did not generate the attack or interact with live equipment.

## Findings at a glance

| Metric | Normal capture | Labelled abnormal capture |
|---|---:|---:|
| Total packets | 195,362 | 69,609 |
| One-second graph bins | 1,995 | 596 |
| Mean packets per bin | 97.93 | 116.79 |
| Median packets per bin | 97 | 116 |
| Minimum packets per bin | 73 | 93 |
| Maximum packets per bin | 108 | 151 |
| TCP conversations | 1 | 497 |
| IPv4 conversations | 1 | 6 |
| TCP analysis-flagged packets | 0 | 255 |

The abnormal capture has approximately 19.3% more packets per one-second bin on average, despite containing fewer total packets over a shorter observation window. The mean is calculated from all exported bins, including the final potentially partial bin.

**Main finding:** All 255 TCP analysis-flagged packets in the abnormal capture were associated with TCP port 8080; zero matched the equivalent filter for port 502. No Modbus exception codes were detected in the abnormal capture. This narrows the observed transport indicators to an additional service but does not establish that the industrial process was unaffected.

## 1. Establish a normal baseline

I opened the normal capture and used Statistics → Conversations. One IPv4 and one TCP conversation accounted for the captured traffic. The visible Modbus traffic contained both reads and writes, unlike the read-only sample in my first project.

| Endpoint | Observed role |
|---|---|
| 192.168.88.201:46600 | Modbus client |
| 192.168.88.31:502 | Modbus server |

![Normal TCP conversation](evidence/normal-conversations.webp)

I then configured Statistics → I/O Graphs with one-second intervals and exported the graph and data.

![Normal traffic graph](evidence/normal-traffic.webp)

[Normal CSV export](evidence/normal-traffic.csv)

The normal sample showed a relatively steady rate. Of the 1,995 bins, 1,796 (90.0%) contained 95–107 packets. No packets were counted in the graph's TCP Errors series, which uses the filter `tcp.analysis.flags`.

## 2. Compare the labelled abnormal capture

I opened the second capture and repeated the same Conversations and I/O Graphs workflow. The first Modbus exchange involved 192.168.88.201 and 192.168.88.100 on port 502. The server address differs from the normal capture; this may reflect different session configuration, so the change alone is not evidence of unauthorised access.

There were six IPv4 conversations, but the main pair accounted for 69,546 of 69,609 packets (99.91%). The other IPv4 conversations included small amounts of broadcast and multicast traffic. The number of TCP conversations increased from one to 497.

![IPv4 conversations in the abnormal capture](evidence/abnormal-conversations.webp)

![Abnormal traffic graph](evidence/abnormal-traffic.webp)

[Abnormal CSV export](evidence/abnormal-traffic.csv)

The abnormal graph has more variation and a higher peak than the normal graph. A separate vertical scale is used in each original Wireshark graph, so the table above provides the numeric comparison. In the abnormal export, 546 of 596 one-second bins exceeded the normal capture's observed maximum of 108 packets; 119 bins contained TCP analysis-flagged packets. These are descriptive findings for this dataset, not a universal alert threshold.

## 3. Determine what the TCP warnings represent

I applied Wireshark's `tcp.analysis.flags` display filter. The resulting 255 packets included duplicate ACKs, acknowledgements for unseen segments, retransmissions and keep-alives. TCP analysis flags are diagnostic annotations, and some (such as keep-alive) are normal behaviour. Acknowledgements for unseen segments may also reflect incomplete capture visibility.

![TCP analysis flags](evidence/tcp-flags-all.webp)

To avoid attributing the warnings to the wrong application, I used service-specific display filters:

| Filter | Matching packets |
|---|---:|
| `tcp.analysis.flags` | 255 |
| `tcp.port == 8080` | 8,484 |
| `tcp.port == 8080 && tcp.analysis.flags` | 255 |
| `tcp.port == 502 && tcp.analysis.flags` | 0 |
| `modbus.exception_code` | 0 |
| `http.request` | 504 |
| `http.request && tcp.port == 8080` | 493 |

![All 255 TCP flags match port 8080](evidence/tcp-flags-port-8080.png)

![No TCP analysis flags on Modbus port 502](evidence/tcp-flags-port-502.webp)

![No decoded Modbus exception codes](evidence/modbus-exceptions.webp)

## 4. Examine the additional application traffic

I found repeated HTTP GET requests to a runtime logging service on TCP port 8080; HTTP 200 OK responses were also visible in the packet list. The broader HTTP request filter included SSDP discovery traffic. Adding the TCP port condition narrowed the result to 493 matching packets.

![HTTP request filter result](evidence/http-requests.webp)

The presence of repeated requests and additional connections explains why I would investigate the HTTP service further. It does not independently prove a flooding attack, service unavailability, unauthorised access or resource exhaustion.

## Assessment and recommended next steps

**Assessment:** The labelled abnormal capture shows higher traffic volume per second, more TCP conversations and additional HTTP activity compared with the supplied normal capture. The observed TCP analysis flags were concentrated on port 8080, not the Modbus port. Both signs of abnormal behaviour and alternative explanations merit further investigation.

In an operational environment I would:

- Validate expected endpoints, service roles and known maintenance or monitoring activity against the asset inventory and change records.
- Review application and host metrics, network telemetry and response-time trends for signs of resource pressure or lost service availability.
- Verify whether industrial control communications and equipment telemetry remained within expected operational limits.
- Preserve evidence and escalate the findings to the OT security and operations teams, coordinating any response to avoid unnecessary interruption of the physical process.

I would not recommend immediately disconnecting the device solely on the basis of this packet capture.

## Evidence and limitations

- I performed the Wireshark conversation inspection, filtering, graph configuration and exports with step-by-step guidance. CSV calculations and report organisation were assisted.
- The two research captures have different durations and server addresses; they are not a controlled before-and-after observation of an identical endpoint configuration.
- The normal capture is a candidate comparison baseline, not proof of approved behaviour across all industrial networks.
- The original exported graphs and numerical data are supplied, along with screenshots from my own analysis session. The source packet captures remain linked at their publisher rather than redistributed.
- The capture alone cannot establish the attack mechanism, authorisation status, device health, response-time degradation, or physical process impact.
- This is a learning exercise, not production SOC or OT incident-response experience.

**Related project:** [08 | Jira incident triage and escalation assessment](../project-8-ot-incident-triage/README.md).

## Supplementary evidence

These additional screenshots are from the supplied research captures. They record the investigation steps rather than proving compromise.

| Normal capture | Flooding-labelled capture |
| --- | --- |
| [Modbus packet overview](evidence/normal-modbus-packet-overview.webp) | [Modbus packet overview](evidence/abnormal-modbus-packet-overview.webp) |
| [IPv4 conversation](evidence/normal-ipv4-conversation.webp) | [IPv4 conversation durations](evidence/abnormal-ipv4-conversation-durations.webp) |
| [I/O graph settings](evidence/normal-io-graph-settings.webp) | [I/O graph settings](evidence/abnormal-io-graph-settings.webp) |
| — | [IPv6 conversations](evidence/abnormal-ipv6-conversations.webp) |
| — | [IPv6 conversation durations](evidence/abnormal-ipv6-conversation-durations.webp) |
| — | [TCP port 8080 traffic](evidence/port-8080-traffic.webp) |
| — | [HTTP request filter including discovery traffic](evidence/http-requests-all-protocols.webp) |
