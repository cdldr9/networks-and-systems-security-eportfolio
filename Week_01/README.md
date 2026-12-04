# Week 01 · Foundations of Computer Security

I use the CIA triad to distinguish the immediate effect of a security incident from its longer-term consequences. For my career exercise, I compare graduate roles in security operations and consulting against specific evidence from my degree and work experience.

## 1. CIA triad case analysis

| Workshop case | My primary classification | My reasoning and secondary effects |
| --- | --- | --- |
| Equifax, 2017 | Confidentiality | I classify the exposure of personal data as the main harm because people lost control over who could access information used for credit and identity checks. The risk of later identity fraud is consequential. The incident description does not establish that the original files were modified. |
| Stuxnet | Integrity | I prioritise integrity because the malware manipulated an industrial control process. The physical disruption also impaired availability. The order matters because changes to trusted control signals caused the operational damage. |
| Dyn DNS disruption, 2016 | Availability | I prioritise availability because legitimate users lost reliable name resolution. Sites could remain operational behind a DNS dependency that users could not reach. The outage alone does not establish tampering with DNS records. |
| Colonial Pipeline, 2021 | Availability | I treat the operational shutdown as the decisive consequence. Ransomware affects data and system state, but the shutdown had the most immediate effect on fuel distribution. I would avoid inferring that attackers directly controlled the pipeline equipment from the outage alone. |
| MOVEit, 2023 | Confidentiality | I identify unauthorised collection of information from a trusted file-transfer system as the central impact. Applying workarounds or removing systems from service can affect availability during response. I would assess that separately from the original loss of confidentiality. |
| SolarWinds, 2020 | Integrity | I focus on the compromised build and update distribution path. Customers received code different from the code they believed they were installing. The update enabled follow-on access in some environments, so confidentiality became an important secondary concern. |

I classify covert observation without alteration as passive. Disruption, injected software and manipulation of configuration or control signals are active. A single incident can include both. For a file-transfer service, I would apply least privilege to service accounts, maintain data-access logs, set explicit trust boundaries for suppliers and rehearse recovery. For critical infrastructure, I would distinguish the IT and operational technology boundaries because an IT incident may still justify a precautionary operational shutdown.

### Two-minute discussion outline

I would use SolarWinds to separate the mechanism from the consequence. An apparently trusted update carried modified code, so integrity was the first trust failure. Affected customers then had to investigate where the update had been installed and whether follow-on access actually occurred. That distinction changes incident response. I would preserve update and endpoint records, look for corroborating evidence and avoid treating every download as a confirmed compromise. I would also check which credentials and data were accessible to the affected systems before deciding how far the response should extend.

The example explains why code signing depends on the security of the build and signing process. If the build output was already compromised, a valid signature can still accompany untrusted code. I would add isolated builds, scoped signing credentials and monitoring of what was distributed. I would test the response by asking whether the team can identify every installation with the affected version and determine when it was deployed. I would also check whether the team has a way to revoke trust in an update while keeping critical services available. This makes the CIA triad useful for choosing and testing real controls.

## 2. Graduate role research

Research snapshot dated **1 December 2026**. The [posting notes](Role_Posting_Notes.md) record the responsibilities and advertised requirements so I can retain the comparison after the links expire.

| Employer and posting | My fit assessment |
| --- | --- |
| [CGI · Technical Graduate – Cyber Security 2027](https://targetjobs.co.uk/jobs/technical-graduate-cyber-security-2027-253555) | I see a close fit because the role spans monitoring, vulnerability management and IAM, and CGI describes ownership and collaboration as part of its culture. The London option and structured early-career training suit me, although I would confirm client travel and vetting requirements before relying on a particular placement. |
| [Capgemini · Graduate Cyber Security Consultant 2027](https://careers.capgemini.com/job/London-Graduate-Cyber-Security-Consultant-2027/1461730233/) | I would be interested in explaining security decisions to clients and learning across technical security and GRC. The two-year Empower programme and team-based work appeal to me, and I would factor in client-site travel and check the advertised clearance conditions privately. |
| [Harbour Energy · Graduate Cyber Security Analyst](https://careers.harbourenergy.com/job/London-Graduate-Cyber-Security-Analyst-SW1W-9SZ/1378413755/) | I see a strong fit because the London role rotates through operations, governance and data protection and offers a route into incident triage. I am interested in how an energy company protects essential operations, and I would ask how much time graduates spend on investigations versus audit work. |

I use employer descriptions to identify stated culture and cite evidence I can verify. CGI’s ownership approach, Capgemini’s published values and Harbour Energy’s careers material inform the comparison. I would use anonymous employee reviews as prompts for interview questions because different teams and locations can offer different experiences.

## Personal Career Reflection

### Which cybersecurity career interests me most?

I am particularly interested in becoming a Cyber Security Analyst, with a focus on network security, threat detection and incident response. I enjoy investigating suspicious network activity, identifying potential vulnerabilities and understanding how organisations can protect their systems against cyber threats.

### Which skills do I already have?

Through my Computer Science (Cybersecurity) degree, I have developed skills in:

- Network traffic analysis and security monitoring.
- Python programming and problem-solving.
- TCP/IP protocols and network communication.
- Vulnerability identification and security analysis.
- Encryption, authentication and access control.
- Technical documentation and reporting.
- Evaluating the effectiveness and limitations of security controls.

### Which skills do I need to improve?

I would like to improve my practical experience with Security Information and Event Management (SIEM) systems, incident response procedures and advanced threat detection techniques.

To achieve this, I plan to analyse more network traffic captures, practise investigating security alerts and develop my understanding of industry-standard security monitoring tools.

### How does my NIDS project relate to this career?

My Network Intrusion Detection System (NIDS) project directly relates to my career interests. I developed a Python-based system using Scapy to analyse saved network traffic captures and detect suspicious TCP SYN port-scanning activity.

Through this project, I strengthened my understanding of network protocols, detection thresholds, security alerts and false positives. I also learnt how detection systems can support security analysts when investigating potentially malicious activity.

One limitation of my system is that it analyses previously captured network traffic rather than monitoring traffic in real time. In future, I would like to extend it to support live monitoring and additional detection techniques.

This project has strengthened my interest in pursuing a career in cyber security operations and threat detection.

### Skills gap analysis

| Required skill or qualification | I have this skill | Evidence or example | How I will develop it |
| --- | --- | --- | --- |
| Relevant degree or equivalent | Developing | I am studying BSc Computer Science (Cybersecurity) at Goldsmiths. | I will record the final result once awarded and check each degree threshold. |
| Core networks, threats, firewalls, malware, phishing, encryption and access control | Developing | My Information Security and Networks and Operating Systems modules and my NIDS mini-project cover part of this range. | I will explain the route from network event to firewall decision and incident note using a diagram. |
| Analytical thinking, problem-solving and attention to detail | Yes | I used packet-level criteria in my NIDS work and investigated connectivity and port issues in socket labs. | I will include an expected result, actual result and false-positive example. |
| Written and spoken communication | Yes | During my cybersecurity placement I prepared findings for the website owner. Restaurant supervision gives me examples of clear communication under pressure. | I will prepare a technical summary and a one-paragraph management version. |
| Teamwork, collaboration, constructive challenge and client flexibility | Yes | I have worked with colleagues under time pressure in hospitality and during placements. | I will prepare one example of handling a disagreement and confirm travel expectations. |
| Organisation, time management and reliability | Yes | I balance university assignments and restaurant supervision. | I will keep a weekly time box with a measurable output. |
| Curiosity, technology interest, security advocacy and development | Yes | I chose cybersecurity coursework and an offline detection project. | I will maintain short reading notes and identify one control improvement per case. |
| Monitoring, phishing triage, incident handling and escalation | Developing | My NIDS project supports pattern detection and my ransomware coursework supports incident analysis. | I will produce an alert triage decision with evidence, severity and a containment handoff. |
| Vulnerability assessment and remediation tracking | Developing | My placement involved reviewing HTTPS and security headers. | I will track three defensive findings from discovery to owner, fix and retest. |
| IAM, data protection and privileged access | Developing | I can distinguish authentication from authorisation and discuss access controls. | I will design a joiner–mover–leaver process and test a role change. |
| GRC, audit evidence and control frameworks | Developing | I evaluated controls in coursework. I have limited formal audit-mapping practice. | I will map three controls to an incident scenario using NIST CSF and compare ISO 27001 and IEC 62443 at a high level. |
| Cloud security, application and infrastructure security, DevSecOps and OT | Developing | I have used Docker and built small network and web services in coursework. | I will document a CI check, least-privilege cloud permissions and an IT/OT trust boundary. |
| Linux, Red Hat, data engineering and Elastic/SIEM | Developing | I used Linux commands, Docker and Python in coursework. | I will load synthetic security events into a SIEM or local analytics tool and document a reproducible query. |
| Microsoft 365, Azure and Defender | Developing | I have foundational security knowledge and limited direct evidence in this stack. | I will use Microsoft Learn and distinguish availability of platform access from reading alone. |
| Python or PowerShell | Yes for Python, developing PowerShell | My PCAP project and networking labs provide Python examples. | I will practise exporting and filtering logs using PowerShell. |
| AI and emerging data-security risks | Developing | My data programming coursework gives me a base for understanding data workflows. | I will document one example of sensitive data exposure or untrusted input in a security workflow. |
| Certification, cyber labs, internship or society activities | Yes for placement and labs, no certificate evidenced | I completed a short cybersecurity placement and can evidence university labs. | I will start an entry-level programme and record any award only after completion. |
| BPSS/SC or higher vetting and UK travel | To verify privately | The roles advertise different eligibility and travel expectations. | I will check each employer’s process and confirm my own circumstances privately. |

### My three priorities

1. **Security monitoring and triage.** Within two weeks I will analyse a synthetic event set, record two investigation decisions and explain one false positive. I will keep a query, relevant log lines and an escalation note.
2. **Cloud IAM and secure delivery.** Within four weeks I will document a least-privilege design for a small service. I will show which role can read a resource, which role receives a denial and how I can verify the difference.
3. **Risk and remediation communication.** Within six weeks I will create a short risk register for three findings and produce one before-and-after defensive check. I will assign a control owner and explain residual risk in plain English.

I would prioritise Harbour Energy for early operational breadth, CGI for a mix of security operations and technical delivery, and Capgemini for client advisory experience. The comparison makes my next steps measurable. I can already explain detection logic, and the main evidence gap is showing how an alert leads to a documented decision and verified remediation.

## Sources

- Workshop brief, Week 01, “Confidentiality, Integrity, and Availability” and “Assessment Introduction.”
- [FTC · Equifax data breach settlement](https://www.ftc.gov/enforcement/refunds/equifax-data-breach-settlement)
- [CISA · Emergency Directive 21-01 on SolarWinds Orion](https://www.cisa.gov/news-events/directives/ed-21-01-mitigate-solarwinds-orion-code-compromise)
- [CISA · CL0P exploitation of MOVEit](https://www.cisa.gov/news-events/cybersecurity-advisories/aa23-158a)
- [US Department of Justice · Colonial Pipeline ransom recovery](https://www.justice.gov/archives/opa/pr/department-justice-seizes-23-million-cryptocurrency-paid-ransomware-extortionists-darkside)
- [NIST · Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [CGI ownership and culture](https://www.cgi.com/uk/en-gb/careers/life-at-cgi/be-an-owner), [Capgemini UK values and ethics](https://www.capgemini.com/gb-en/about-us/who-we-are/values-and-ethics/), [Harbour Energy careers](https://www.harbourenergy.com/careers/).
