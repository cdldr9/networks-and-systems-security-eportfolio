# Week 07 · Penetration Testing

I compare how test scope and access influence the evidence I can collect. The practical verifies a service created for the exercise on loopback, and I compare a published registration record with a synthetic IP attribution example.

## 1. Scope and test design

| Approach | What I could learn | What I would account for |
| --- | --- | --- |
| Black box | A tester sees the application’s exposed behaviour and headers with minimal prior knowledge. | Missing version details and hidden authenticated routes can limit coverage. |
| White box | Source code and architecture help explain why controls succeed or fail, and help target verification. | Internal assumptions can influence which paths the tester examines. I would still verify how the service behaves from the authorised boundary. |
| Scenario-driven | A focused case such as a lost device can test multiple services and response teams against a realistic risk. | I would define the expected controls, data that may be accessed and criteria for stopping. |
| Detection and response | A scoped exercise can measure whether the team sees an event, triages it and hands it off. | I would capture timestamps and ensure that the purpose and observed results are clear to the authorised stakeholders. |

I would document asset owners, scope, dates and times, approved activities, stop conditions and an incident contact in written rules of engagement. Reconnaissance and enumeration identify characteristics and exposed services. Assessment asks whether a weakness appears to exist, while any authorised validation phase has separately agreed boundaries. Reporting records supporting evidence, impact, remediation and the result of a retest. I would choose a bespoke software review when a client needs detailed advice about a specific application.

## 2. Registration, headers and listener evidence

I can run `python Week_07/asset_inventory.py` from the root. The [source](asset_inventory.py) uses an [offline registry fixture](evidence/registry_fixture.json) and starts a local server on an OS-assigned port. The [execution log](evidence/execution.txt) records what was observed.

| Component | Observed evidence | What I can infer |
| --- | --- | --- |
| Domain registration | The [registry extract](evidence/example_com_rdap_excerpt.json) for IANA’s documentation domain, `example.com`, reports the object class `domain`, a registrar handle, and client-side restrictions on transfer, updates and deletion. | I can identify which kind of record I am reading. The status codes describe registration controls and do not establish where the application is hosted. |
| IP attribution | The fixture uses `portfolio.example` and `192.0.2.10`. The registrar and hosting provider fields differ. | A domain registration record and IP allocation or geolocation provide distinct views. A hosted IP may be shared and its attribution does not establish ownership of a particular service. |
| HEAD response | The local service returned `200` and `Content-Type: text/plain`. The `Server` header was absent. | The endpoint responded to the request. A missing banner does not establish a server identity or a secure configuration. |
| Listener state | The connection used by the HEAD request succeeded. Reconnecting after shutdown returned connection refused. | I verified the behaviour of a known service at two moments. A refused local connection is distinct from a timeout, where packet loss or a filter can also explain the result. |
| White-box cross-check | The local source specifies the exact handler and omitted server header. | Source review establishes which component provided the result in this fixture. In an external test, I would treat a banner as a clue that needs confirmation. |

Domain registration data can be queried through RDAP for supported registries. DNS resolution maps a name to records and may reveal the address of a proxy or CDN. IP geolocation estimates an address’s location. I would label each source accurately and keep public contact information out of my portfolio.

## 3. Reflection and workshop coverage

The seminar introduces Python port discovery and Nmap service detection. This entry includes a published RDAP extract, a synthetic IP attribution record and evidence from a single service created by the script. A multi-port scan and Nmap version-detection output remain outside this reference run. If I have authorised workshop results, I can include a redacted excerpt so I can compare a reported service version with known asset information. I would avoid claiming a vulnerability from a service name or version alone because banners may be imprecise and vendor fixes may be backported.

The evidence connects to my NIDS project. A listener state tells me about a local asset at a particular time. A detection based on connection patterns tells me about traffic seen at a monitoring point. I would correlate both before proposing containment. Legitimate administrative activity can explain traffic that otherwise looks unusual.

## Sources

- Week 07 seminar handout, reconnaissance, test types, methodology and Nmap.
- [ICANN · Registration Data Lookup](https://lookup.icann.org/en)
- [IANA · Example domains](https://www.iana.org/help/example-domains)
- [Verisign registry · example.com RDAP record](https://rdap.verisign.com/com/v1/domain/example.com)
- [IETF RFC 5737 · IPv4 Address Blocks Reserved for Documentation](https://datatracker.ietf.org/doc/html/rfc5737)
- [Nmap reference guide](https://nmap.org/book/man.html)
