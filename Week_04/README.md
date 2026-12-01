# Week 04 · Malicious Software

I relate malware categories to observable behaviour. A virus modifies or attaches to a host file. A worm spreads between systems independently. A trojan appears legitimate to induce execution. Spyware collects information without consent, and a rootkit conceals activity or privileged access. These categories can overlap. I would choose collection points based on what I expect to observe rather than infer the category from one alert.

## 1. Baseline and suspicious changes

The [defensive lab](monitor_lab.py) records file name, SHA-256 and UTC time in the [baseline CSV](evidence/file_baseline.csv). It excludes symlinks and compares add, delete and modify events. The sample demonstrates that a same-length change from `mode=read` to `mode=edit` still changes the hash. Size and timestamps are useful timeline metadata, but they are weaker indicators of content identity.

I would treat a mismatch as proof of a content difference under the comparison’s assumptions. A legitimate update can cause the same signal, so I would verify signed release records and rebaseline through change control. A compromised host can falsify the view the checker receives. I would keep a reviewed baseline outside the host, protect its write permissions, and corroborate alerts with independent telemetry. Where necessary, I would verify a disk image or snapshot offline. I would isolate and preserve evidence before automatic restoration. Restoring only after validating the source and signature reduces the risk of reinstating compromised files.

## 2. Signature checks

The script searches for the five workshop markers in benign text. The positive fixture raises five matches, and the clean fixture raises none. This illustrates why `import os` or a literal match in documentation carries little weight. Changed representations can cause a static signature to miss related files, while common text can generate noise. I would combine signatures with runtime and contextual indicators such as an unexpected process lineage, a new outbound destination and a baseline change. Detection logic should record why it fired so analysts can tune it.

## 3. Propagation model and containment

The model uses 100 abstract hosts, 80 of them susceptible, with one initial infection. A contact selects a host in memory. Newly infected hosts contribute in the next round. I compare 30 fixed seeds across three scenarios.

| Scenario | Mean infected by round 4 | Mean infected by round 8 |
| --- | ---: | ---: |
| Two contacts per infected host | 33.1 | 79.6 |
| Four contacts per infected host | 74.1 | 80.0 |
| Four contacts, isolated 20-host segments | 15.9 | 16.0 |

Doubling contact attempts changes the speed of spread, while the segmented scenario limits the accessible population. This is a teaching result based on perfect isolation and repeated random contacts. Real networks include shared services, permitted routes and different host susceptibility. I would use outbound rate limits to slow early spread and segmentation to limit reach. An anomaly alert can trigger review, but isolation decisions need reliable asset context because broad blocking can interrupt legitimate operations.

## 4. Layered monitoring design

| Layer | Proposed decision and action |
| --- | --- |
| Prevention | Patch exposed services. Limit service privileges and use segmentation with explicit rules. Train staff to report suspicious attachments early. |
| Detection | Count outbound connection events per host and minute from trusted logs, then correlate with process and file-integrity evidence. In the prototype, more than five events trigger an alert. |
| Triage | Confirm expected maintenance, asset role and destination diversity before classifying the host. Preserve the event and relevant logs. |
| Containment and recovery | Isolate confirmed affected systems, validate known-good backups before restoring and record recurrence checks. |

The [execution evidence](evidence/execution.txt) shows that both the synthetic anomaly and a legitimate batch backup crossed the threshold. A host at exactly five did not cross it. I would handle the false positive with per-role baselines and a reviewed maintenance calendar. For a learned detector I would use authorised, minimised telemetry, separate training and evaluation periods and track precision and missed detections over time. During a real incident I would identify the first failed control from a timeline. Initial access, missed detection and failure to contain are different problems and can happen in different orders.

To reproduce the lab from the root, I can run `python Week_04/monitor_lab.py`. The script rewrites the baseline using a fresh timestamp. The simulation and events are synthetic. Any group discussion I took part in can be reflected here using my own contribution.

## Source

- Week 04 seminar handout, Sections 1–5.
