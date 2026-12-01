# Week 03 · Authentication and Access Control

I examine what happens before, during and after a password check. The [reference script](auth_lab.py) covers a password meter, hashing, salt and pepper, TOTP enrolment and the combined authenticator.

## 1. Password strength and hashing

The meter awards points at 8 and 12 characters and for four ASCII character groups. `Pass123` scored 3/6 and `MyP@ssw0rd` scored 5/6 in the reference run. I interpret the difference as a property of the meter. Familiar substitutions and keyboard patterns can still make a high-scoring string easy to guess. The `length × log₂(pool size)` value assumes independent, uniformly random choices. I would use a blocklist and a sufficient minimum length for registration, with composition scores reserved for explaining what the heuristic can see. The demo uses a 15-character minimum and a deliberately small blocklist.

I compare a fixed public input across MD5, SHA-256 and bcrypt cost 12. The benchmark reports the median of five batches, normalised per call. MD5 and SHA-256 both took under 0.001 ms per call in the reference environment. Bcrypt took about 253 ms per call there. The values depend on the interpreter, hardware and work factor. They demonstrate the relative cost of a single calculation and cannot estimate time to recover a particular password. This benchmark covers the defensive cost comparison in the worksheet’s dictionary-attack challenge. It does not search candidate passwords or recover a hash.

## 2. Salts and pepper

A repeated unsalted input gives the same SHA-256 digest. Two fresh random salts give different outputs, so an attacker who steals a database cannot reuse one precomputation across all accounts. A salted fast hash still lets an attacker try guesses cheaply for a particular account. A secret pepper kept outside the database changes what a database-only compromise reveals. In the combined demo, HMAC-SHA-256 creates a fixed-size peppered representation before bcrypt, which generates its own per-record salt and embeds the salt and cost in the stored hash. The pepper exists only in the running process for this demonstration. I would store it in managed secret storage and plan how to handle rotation, which may require user password resets if the old pepper has been lost or exposed.

## 3. Second factor and verification

TOTP combines a shared secret with a time step. The QR code contains the provisioning secret, so I would keep it private. The reference tests generated a teaching QR, verified codes at controlled times and independently checked a published RFC 6238 test vector. To compare against an authenticator app, I can run `python Week_03/auth_lab.py --qr /tmp/totp_qr.png --phone-check`, open the image while the script waits, scan it and enter the displayed code in the terminal. The input stays hidden and the script reports the result. I would record agreement in words and delete the teaching QR and app enrolment after checking. The reference results cover automated verification and QR generation. A phone comparison remains a personal check.

The tests also cover weak registration, an unknown user, an incorrect password, a malformed code, a valid login, rejection of a replay and acceptance in a new time step. The in-memory replay record only protects one process for the life of that process. Across several workers I would use an atomic record per account and time step, enforce login rate limits, and test both clock skew and recovery procedures. The example verifies the current step only, which limits accepted codes at the cost of sensitivity to clock drift.

## 4. Reflection

I prefer TOTP to SMS where a second factor might otherwise depend on a phone number or carrier infrastructure. A phishing proxy can still solicit and relay a TOTP code in real time. For a high-value account I would consider phishing-resistant passkeys. Password verification and a TOTP check establish confidence about who is signing in. I would enforce authorisation as a separate decision by checking what the authenticated identity is allowed to access. The demo stores the test secret in memory and does not include a real authorisation layer, secure recovery, production persistence or a live login service.

## Reproduction and sources

From the repository root, I can run `python Week_03/auth_lab.py`. The [reference output](evidence/execution.txt) records values and the control tests.

- Week 03 seminar handout, Sections 1–6.
- [NIST SP 800-63B-4 · Authentication and Authenticator Management](https://pages.nist.gov/800-63-4/sp800-63b.html)
- [OWASP · Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html)
- [IETF RFC 6238 · TOTP](https://datatracker.ietf.org/doc/html/rfc6238)
- [PyOTP documentation](https://pyauth.github.io/pyotp/)
