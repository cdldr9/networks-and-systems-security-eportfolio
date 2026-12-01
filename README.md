# Networks and Systems Security E-Portfolio

This portfolio follows the workshop sequence from the CIA triad to defensive verification and assessment review. Each practical entry pairs the security concept with a method, evidence and a reflection on what the result supports.

| Week | Workshop | Evidence |
| --- | --- | --- |
| [01](Week_01/README.md) | Foundations of Computer Security | CIA case analysis and graduate career skills matrix |
| [02](Week_02/README.md) | Foundations of Network Security | RSA/AES over loopback TCP, negative cases and peer discussion worksheet |
| [03](Week_03/README.md) | Authentication and Access Control | Password scoring, hashing benchmark, salts, pepper and TOTP controls |
| [04](Week_04/README.md) | Malicious Software | File baseline, signature test, propagation model and defensive alerts |
| [05](Week_05/README.md) | Web Security | Defensive web control tests and saved HTML reporting example |
| [06](Week_06/README.md) | Binary Analysis & Symbolic Execution | Static triage of Microsoft Process Monitor with hashes, imports and YARA |
| [07](Week_07/README.md) | Penetration Testing | Scope analysis, registration data fixture and verified loopback listener |
| [08](Week_08/README.md) | Assessment Feedback | Rubric review, feedback record and submission checks |

## Evidence and authorship

The execution files contain actual output from the Codex-assisted reference runs. I need to reproduce the practicals and attach or identify my own observations before presenting them as my personal work. The first-person analysis is editable draft material. Week 2 includes fields for my actual joint peer reflection, and Week 8 includes fields for my workshop feedback if I received it. The limitations of the practical alternatives are documented in Weeks 3, 5 and 7.

AI assistance was used to research and draft this portfolio, create the reference scripts and run verification in a separate environment. Before submission, I will record my own contribution and check the module’s AI-use rules.

## Run the reference practicals

From the repository root, set up Python 3.12 or later.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
```

Each practical has its own command and supporting evidence. Week 6 requires the official Microsoft sample. Use [.gitignore](.gitignore) to keep dependencies, local keys, executable samples and authenticator QR codes outside the public repository. Review the [Week 8 submission checks](Week_08/README.md) before sharing the public link.
