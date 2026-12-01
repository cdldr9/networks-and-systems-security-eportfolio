"""Read a single loopback frame and authenticate it before returning plaintext."""
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from sender import CONTEXT, LIMIT, OAEP


def read_exact(stream, size):
    data = bytearray()
    while len(data) < size:
        chunk = stream.recv(size - len(data))
        if not chunk:
            raise ValueError("truncated frame")
        data.extend(chunk)
    return bytes(data)


def receive(listener, private_key):
    with listener.accept()[0] as peer:
        peer.settimeout(3)
        size = int.from_bytes(read_exact(peer, 4), "big")
        wrapped_size = private_key.key_size // 8
        if not wrapped_size + 28 <= size <= LIMIT:
            raise ValueError("invalid frame length")
        body = read_exact(peer, size)
        key = private_key.decrypt(body[:wrapped_size], OAEP)
        nonce_end = wrapped_size + 12
        return AESGCM(key).decrypt(body[wrapped_size:nonce_end], body[nonce_end:], CONTEXT)
