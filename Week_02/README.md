# Week 02 · Foundations of Network Security

I focus on how a sender can protect a message in transit and how the receiver can tell whether the message changed. I use the workshop hybrid design as the starting point and keep the demonstration on loopback TCP.

## 1. RSA, AES and framing

| Component | How it is used | What it provides |
| --- | --- | --- |
| RSA-2048 with OAEP and SHA-256 | The sender wraps a randomly generated 256-bit AES key with the recipient’s public key. The receiver unwraps it with the matching private key. | A way to deliver one small symmetric key to the private-key holder. |
| AES-256-GCM | The sender encrypts a message using a new AES key and 12-byte nonce. The receiver verifies the tag before using the plaintext. | Confidentiality and integrity for the message and integrity for the associated protocol context. |
| TCP socket | The sender writes a four-byte big-endian body length followed by the wrapped key, nonce and ciphertext with tag. The receiver reads exact lengths and enforces a ceiling and timeout. | Ordered byte delivery with explicit message framing at the application layer. |

The handout uses AES-CFB and serialises the payload with Python pickle. I would choose GCM because CFB alone does not authenticate the ciphertext. I would also use the bounded binary format because parsing incoming pickle data can execute code. TCP can split or combine writes, so the receiver loops until it has the expected number of bytes. Splitting the sender’s writes exercises this design, although TCP and the operating system may coalesce them. The [key generator](generate_keys.py) serialises the shareable public key to PEM in memory. The [sender](sender.py) reloads that representation. The [receiver](receiver.py) has the private key in memory for the duration of the run.

## 2. Reproduction and evidence

From the repository root, I can run `python Week_02/hybrid_demo.py`. The [reference output](evidence/execution.txt) records six checks against the [source](hybrid_demo.py).

| Check | Result in reference run | Interpretation |
| --- | --- | --- |
| Repeat encryption | Frame changed | New randomness changes the encrypted representation of identical plaintext. |
| Valid local exchange | Receiver recovered the exact message | Key handling, framing and decryption work together on a valid exchange. |
| Modified tag | Rejected | A changed authentication tag blocks message use. |
| Truncated or oversized body | Both rejected | The receiver detects incomplete input and enforces the allocation limit. |
| Wrong private key | Rejected | The second recipient key could not unwrap the session key. |

## 3. Reflection

I can explain the difference between successfully decrypting a message and knowing who sent it. Anyone with the public key can form a fresh encrypted message, and GCM alone does not identify a sender. The example obtains a trusted public key directly from the same process, so it does not exercise identity distribution. It accepts a repeated valid frame and uses RSA key transport, so a later private-key compromise could expose recorded sessions. For an application I would use a standard TLS configuration with certificate verification. If client identity mattered, I would configure client authentication at the appropriate layer. Compared with a successful plaintext round trip, the rejection cases give me stronger evidence about where an invalid input is stopped.

## 4. Workshop peer activity

I can use the [peer feedback worksheet](Peer_Feedback.md) alongside my [Week 1 career research](../Week_01/README.md).

## Sources

- Week 02 seminar handout, “Setting up” and “Peer Discussion and Feedback.”
- [Cryptography · AEAD and AES-GCM](https://cryptography.io/en/latest/hazmat/primitives/aead/)
- [Cryptography · RSA and OAEP](https://cryptography.io/en/latest/hazmat/primitives/asymmetric/rsa/)
- [Python documentation · pickle security warning](https://docs.python.org/3/library/pickle.html)
