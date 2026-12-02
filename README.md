# Networks and Systems Security E-Portfolio

I’ve organised my portfolio by workshop. For each week, I explain what I worked on, show a result and link to the code, evidence or longer reflection. I’ve also included my [quiz screenshots](Quizs.md).

[Week 1](#week-1--foundations-of-computer-security) · [Week 2](#week-2--foundations-of-network-security) · [Week 3](#week-3--authentication-and-access-control) · [Week 4](#week-4--malicious-software) · [Week 5](#week-5--web-security) · [Week 6](#week-6--binary-analysis-and-symbolic-execution) · [Week 7](#week-7--penetration-testing) · [Week 8](#week-8--assessment-feedback)

## How I organised my portfolio

| Choice | Why I made it |
| --- | --- |
| Weekly folders | I kept each workshop’s code, notes and results together so I can revisit an exercise easily. |
| GitHub README | I used Markdown to bring the weekly summaries and key results together on one page. |
| Saved outputs and screenshots | I show the most useful results alongside my explanations and link to the full evidence for more detail. |

## How to run the practicals

From the repository root, use Python 3.12 or later. On macOS, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Run the weekly commands from the repository root with the environment active. The Week 6 notes explain where to obtain the Process Monitor sample.

## Week 1 · Foundations of Computer Security

I used the CIA triad to explain how security incidents affected confidentiality, integrity and availability. For SolarWinds, I identified integrity as the first trust failure because a compromised build process distributed modified software through a trusted update channel.

I also compared graduate security roles at Harbour Energy, CGI and Capgemini. This helped me identify two skills I want to develop: investigating alerts and explaining security risks clearly to clients.

[Case analysis and skills matrix](Week_01/README.md) · [Role research notes](Week_01/Role_Posting_Notes.md)

## Week 2 · Foundations of Network Security

I looked at how two processes can exchange an encrypted message over a TCP socket. The demonstration uses RSA-OAEP to protect the AES key and AES-GCM to encrypt the message and detect changes to it. I learnt why the receiver needs to know how many bytes to read when TCP delivers data as a stream.

```bash
python Week_02/hybrid_demo.py
```

### Evidence from the reference run

| Test | Observed result |
| --- | --- |
| Valid message | The receiver recovered the original message. |
| Modified authentication tag | The receiver rejected the message. |
| Truncated or oversized frame | The receiver rejected both inputs. |
| Different private key | The receiver could not unwrap the AES key. |

I wrote an individual reflection on my career goals. I want to get better at explaining how I would investigate a network alert and demonstrate least privilege in a practice environment.

[Workshop write-up](Week_02/README.md) · [Execution log](Week_02/evidence/execution.txt) · [Individual reflection](Week_02/Peer_Feedback.md)

## Week 3 · Authentication and Access Control

I compared password scoring, hashing, salts, pepper and time-based one-time passwords. I learnt that a hashing benchmark measures the cost of one calculation in a particular environment. The reference run also tested whether a previously accepted code could be used again in the same time step.

```bash
python Week_03/auth_lab.py
```

### Evidence from the reference run

| Check | Observed result |
| --- | --- |
| Hashing benchmark | MD5 and SHA-256 each took under 0.001 ms per call. Bcrypt at cost 12 took about 253 ms per call. |
| Valid login | The correct password and code were accepted. |
| Code reuse | The previously accepted code was rejected when used again in the same time step. |

The log records automated verification of the one-time codes. A comparison with a phone authenticator would be a separate check.

[Workshop write-up](Week_03/README.md) · [Benchmark and verification log](Week_03/evidence/execution.txt)

## Week 4 · Malicious Software

I explored how file hashes can reveal unexpected changes and how network segmentation can limit the spread of malware in a simulation. The reference monitor detected an edit even though the file size stayed the same. It also flagged a legitimate backup, which helped me see why an analyst needs context before escalating an alert.

```bash
python Week_04/monitor_lab.py
```

### Propagation results from the reference run

| Scenario | Mean infected hosts by round 8 |
| --- | ---: |
| Two contacts per infected host | 79.6 |
| Four contacts per infected host | 80.0 |
| Four contacts per infected host with isolated segments | 16.0 |

[Workshop write-up](Week_04/README.md) · [Full execution log](Week_04/evidence/execution.txt) · [File baseline CSV](Week_04/evidence/file_baseline.csv)

## Week 5 · Web Security

I ran the local web review on my Mac and opened the generated HTML report in Chrome. I used it to check how the example handled SQL parameters and HTML text, and to confirm the security header values in the local configuration.

```bash
python Week_05/web_review.py
```

### Results from my local run

| Check | Result |
| --- | --- |
| SQL parameter binding | Passed |
| HTML text escaping | Passed |
| Header configuration | Passed |

<!-- Once the screenshot is uploaded at this path, remove the comment markers to display it:
![Week 5 HTML report showing three successful local defensive checks](Week_05/evidence/web-review-proof.png)
-->

The workshop also covered Wapiti. My recorded practical focused on local defensive checks. Assessing a deployed application would require evidence of how it responds in that environment.

[Workshop write-up](Week_05/README.md) · [HTML report](Week_05/evidence/defensive_review.html) · [Reference execution log](Week_05/evidence/execution.txt)

## Week 6 · Binary Analysis and Symbolic Execution

I looked at what I could learn about an executable from its hashes, strings, Portable Executable header and imported libraries. The static analysis of Microsoft Process Monitor gave me an example of how to interpret a YARA match.

### Evidence from the reference analysis

| Check | Observed result |
| --- | --- |
| Sample | Microsoft Sysinternals `Procmon.exe`, version 4.13 |
| SHA-256 | Starts with `92725ab52757`. The full hash is in the report. |
| YARA | The rule `ContainsHTTP` matched Process Monitor. The positive and negative controls passed. |

I learnt that a broad string rule can match legitimate software. I would check where the matching string appears and what the executable does before treating the result as a malware indicator.

[Workshop write-up and reproduction steps](Week_06/README.md) · [Full static analysis report](Week_06/evidence/procmon_triage.json)

## Week 7 · Penetration Testing

I compared how the scope and information available to a tester affect what they can verify. The practical used an offline registration example and an HTTP service on loopback. I used the results to understand what a registration record tells me and what I can learn by observing a service respond.

```bash
python Week_07/asset_inventory.py
```

### Evidence from the local listener reference run

| Service state | Observed result |
| --- | --- |
| Running | The local HTTP service returned `200` and `Content-Type: text/plain`. |
| Stopped | The same listener refused the connection. |

The recorded test covers one local service. I discuss multi-port discovery and Nmap service identification in the workshop write-up.

[Workshop write-up](Week_07/README.md) · [Listener output](Week_07/evidence/execution.txt) · [Registration data extract](Week_07/evidence/example_com_rdap_excerpt.json)

[View my quiz screenshots](Quizs.md)
