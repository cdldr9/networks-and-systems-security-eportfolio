"""Exercise RSA-OAEP and AES-GCM using TCP on loopback."""
import socket
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import version
from platform import python_version

from cryptography.exceptions import InvalidTag

from generate_keys import generate_key_pair
from receiver import receive
from sender import LIMIT, seal, send_frame


def round_trip(private_key, frame):
    with socket.socket() as listener, ThreadPoolExecutor(max_workers=1) as pool:
        listener.settimeout(3)
        listener.bind(("127.0.0.1", 0))
        listener.listen(1)
        result = pool.submit(receive, listener, private_key)
        send_frame(listener.getsockname()[1], frame)
        return result.result(timeout=5)


def expect_rejection(private_key, frame, error_type, label):
    try:
        round_trip(private_key, frame)
    except error_type:
        print(f"PASS {label}")
    else:
        raise AssertionError(label)


def main():
    print(f"Python {python_version()} | cryptography {version('cryptography')}")
    key, public_pem = generate_key_pair()
    message = b"Teaching example: confidential over the local socket."
    frame = seal(public_pem, message)
    assert seal(public_pem, message) != frame
    print("PASS fresh encryption produced a different frame")
    assert round_trip(key, frame) == message
    print("PASS TCP receiver recovered the exact message")
    modified = frame[:-1] + bytes([frame[-1] ^ 1])
    expect_rejection(key, modified, InvalidTag, "changed authentication tag rejected")
    expect_rejection(key, frame[:-1], ValueError, "truncated frame rejected")
    bad_length = (LIMIT + 1).to_bytes(4, "big")
    expect_rejection(key, bad_length, ValueError, "oversized frame rejected")
    wrong_key, _ = generate_key_pair()
    expect_rejection(wrong_key, frame, ValueError, "different private key rejected")


if __name__ == "__main__":
    main()
