# Week 06 · Binary Analysis & Symbolic Execution

I use static triage to decide what to investigate next without running the file. The reference sample is Microsoft Sysinternals Process Monitor v4.13, `Procmon.exe`, from the official archive. The file was read as bytes and excluded from the portfolio repository.

## 1. Method and results

| Step | Observed result | My interpretation |
| --- | --- | --- |
| File identification | 4,260,144 bytes. SHA-256 starts `92725ab52757`. The full MD5, SHA-1 and SHA-256 are in the evidence. | I would use SHA-256 for precise sample matching. A digest is an identifier for these bytes. I would use digital signature validation and trusted acquisition records if I needed stronger confidence in provenance. |
| One-bit change | Changing one bit in an in-memory copy produced a SHA-256 beginning `b788c8a9cc93`. | A very small byte change can produce a very different digest. The original sample remained unchanged. |
| Strings | 26,852 printable ASCII runs and 6,891 UTF-16LE runs at a four-character minimum. | I see expected section names and Windows metadata alongside many short coincidental matches. I would use file context and higher minimum lengths when reviewing a noisy corpus. |
| PE header | Entry point RVA `0xaaa30`, preferred image base `0x400000`. | The entry point is relative to the loaded image base. The preferred image base may differ from the actual loaded address. |
| Imports | Examples include `WS2_32.dll` and Windows UI and file-related libraries. | These imports show APIs available to the program. They do not prove that an API was called, when it was called or with what arguments. |
| Candidate artefacts | 23 URL-like strings and two IPv4-looking strings. | I found expected Microsoft and Sysinternals references, and some candidate strings contain adjacent data. Apparent IPs could be version-like values. I would validate each candidate before making it a blocklist entry. |
| YARA | `ContainsHTTP` matched the Microsoft sample and a positive fixture. It did not match the plain-text control. | The string rule behaved as written and generated a match on a trusted utility. That result demonstrates why a generic substring alone is too broad for a malware verdict. |

I would record the acquisition URL, date, filename, size and digest in an investigation record. In this exercise I know the file came from a vendor URL. The triage script did not independently validate Authenticode. For a new version, I expect the hashes and some extracted details to change. Hash identity alone also does not describe a sample’s intentions or runtime behaviour.

## 2. Reproduction

I can download Process Monitor from the Microsoft page, extract `Procmon.exe` into a local directory outside the portfolio, and run this command from the portfolio root.

```sh
python Week_06/static_triage.py /path/to/Procmon.exe
```

The [reference evidence](evidence/procmon_triage.json) includes software versions, sample hashes, printable strings, import examples, candidate indicators and YARA results. The [source](static_triage.py) parses the import directory and extracts up to five imports per DLL in the report. It checks IPv4 syntax and preserves candidate URLs for human review. I would treat the scanner as a small-file lab tool because it reads the whole file into memory.

## 3. Reflection and symbolic execution

The practical steps in the handout cover static analysis. Symbolic execution would instead represent inputs with symbols and propagate conditions along branches. In a benign HTTP parser, I could model the length field as `n`. Flow through a guard `0 <= n <= 4096` adds that range to the accepting path. A later condition `n > 4096` on the same path would be unsatisfiable unless something rewrites or reinterprets `n`. I can use this reasoning alongside the Week 2 boundary tests. Path growth and the accuracy of the environment model limit what I could infer from symbolic execution on a large utility.

I would use the YARA hit to pivot to the relevant strings and identify whether they are user-facing documentation, signature metadata or something that merits a closer review. Static evidence lets me narrow questions quickly. It cannot show the actual destination of runtime traffic, and packed or dynamically loaded code may obscure behaviour. I would choose a second complementary source of evidence before turning any finding into a detection rule.

## Sources

- Week 06 seminar handout, static triage tasks.
- [Microsoft Sysinternals · Process Monitor](https://learn.microsoft.com/sysinternals/downloads/procmon)
- [Microsoft · PE format](https://learn.microsoft.com/en-gb/windows/win32/debug/pe-format)
- [YARA documentation · Writing rules](https://yara.readthedocs.io/en/stable/writingrules.html)
