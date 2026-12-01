"""Defensive authentication controls and a fixed-input hashing benchmark."""
import argparse
import hashlib
import hmac
import math
import secrets
import statistics
import string
from getpass import getpass
from importlib.metadata import version
from pathlib import Path
from platform import python_version
from time import perf_counter_ns, time

import bcrypt
import pyotp
import qrcode

BLOCKLIST = {"password", "password123", "12345678", "qwerty123"}


def password_meter(password):
    groups = (string.ascii_lowercase, string.ascii_uppercase, string.digits, string.punctuation)
    used = [group for group in groups if any(char in group for char in password)]
    pool_size = sum(len(group) for group in used)
    score = int(len(password) >= 8) + int(len(password) >= 12) + len(used)
    estimate = len(password) * math.log2(pool_size) if pool_size else 0
    return (0 if password.casefold() in BLOCKLIST else score), estimate


class Authenticator:
    def __init__(self, pepper):
        self.pepper = pepper
        self.users = {}
        self.last_step = {}

    def password_input(self, password):
        # A fixed-size HMAC representation also avoids bcrypt's 72-byte input limit.
        return hmac.digest(self.pepper, password.encode(), "sha256").hex().encode()

    def register(self, username, password):
        if username in self.users or len(password) < 15 or password.casefold() in BLOCKLIST:
            raise ValueError("registration rejected")
        password_hash = bcrypt.hashpw(self.password_input(password), bcrypt.gensalt(rounds=12))
        secret = pyotp.random_base32()
        self.users[username] = (password_hash, secret)
        return pyotp.TOTP(secret)

    def authenticate(self, username, password, code, at_time):
        if username not in self.users:
            return False
        password_hash, secret = self.users[username]
        if not bcrypt.checkpw(self.password_input(password), password_hash):
            return False
        totp = pyotp.TOTP(secret)
        step = at_time // totp.interval
        if step <= self.last_step.get(username, -1) or not totp.verify(code, for_time=at_time):
            return False
        self.last_step[username] = step
        return True


def median_ms_per_call(operation, batch_size):
    results = []
    for _ in range(5):
        start = perf_counter_ns()
        for _ in range(batch_size):
            operation()
        results.append((perf_counter_ns() - start) / batch_size / 1_000_000)
    return statistics.median(results)


def main(qr_path, phone_check):
    print(f"Python {python_version()} | bcrypt {version('bcrypt')} | PyOTP {version('pyotp')}")
    for example in ("Pass123", "MyP@ssw0rd", "password", "CorrectHorseBatteryStaple"):
        score, estimate = password_meter(example)
        print(f"Meter {example}: {score}/6, theoretical estimate {estimate:.1f} bits")

    fixture = b"public teaching fixture"
    plain_hash = hashlib.sha256(fixture).digest()
    assert plain_hash == hashlib.sha256(fixture).digest()
    salt_a, salt_b = secrets.token_bytes(16), secrets.token_bytes(16)
    assert hashlib.sha256(salt_a + fixture).digest() != hashlib.sha256(salt_b + fixture).digest()
    assert hmac.digest(b"demo key A", salt_a + fixture, "sha256") != hmac.digest(
        b"demo key B", salt_a + fixture, "sha256"
    )
    print("PASS equal unsalted inputs agree, unique salts and different peppers change output")

    reference = pyotp.TOTP("GEZDGNBVGY3TQOJQGEZDGNBVGY3TQOJQ", digits=8)
    assert reference.at(59) == "94287082"
    print("PASS RFC 6238 SHA-1 test vector at Unix time 59")

    salt = bcrypt.gensalt(rounds=12)
    for name, operation, repetitions in (
        ("MD5", lambda: hashlib.md5(fixture, usedforsecurity=False).digest(), 10000),
        ("SHA-256", lambda: hashlib.sha256(fixture).digest(), 10000),
        ("bcrypt cost 12", lambda: bcrypt.hashpw(fixture, salt), 1),
    ):
        print(f"{name:15} {median_ms_per_call(operation, repetitions):.6f} ms median per call")

    auth = Authenticator(secrets.token_bytes(32))
    try:
        auth.register("weak-example", "password")
    except ValueError:
        print("PASS weak registration rejected")
    else:
        raise AssertionError("weak registration accepted")

    password = "teaching example with several words"
    totp = auth.register("demo-account", password)
    for name, supplied_password, code, at_time, expected in (
        ("unknown user", password, "000000", 1_800_000_000, False),
        ("wrong password", "another teaching example", totp.at(1_800_000_000), 1_800_000_000, False),
        ("malformed code", password, "invalid", 1_800_000_000, False),
        ("correct password and code", password, totp.at(1_800_000_000), 1_800_000_000, True),
        ("replay", password, totp.at(1_800_000_000), 1_800_000_000, False),
        ("new step", password, totp.at(1_800_000_030), 1_800_000_030, True),
    ):
        username = "unknown" if name == "unknown user" else "demo-account"
        assert auth.authenticate(username, supplied_password, code, at_time) == expected, name
        print(f"PASS {name}")

    if qr_path:
        # Separate enrolment keeps the fixed-time replay tests independent of live clock checks.
        phone_account = auth.register("phone-check", password)
        qrcode.make(phone_account.provisioning_uri("phone-check", issuer_name="NSS local demo")).save(qr_path)
        print(f"Generated local teaching QR at {qr_path.name}")
        if phone_check:
            code = getpass("Scan the local QR and enter the current code: ").strip()
            accepted = auth.authenticate("phone-check", password, code, int(time()))
            print("Authenticator app code accepted." if accepted else "Authenticator app code rejected.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qr", type=Path)
    parser.add_argument("--phone-check", action="store_true")
    options = parser.parse_args()
    if options.phone_check and not options.qr:
        parser.error("--phone-check requires --qr")
    main(options.qr, options.phone_check)
