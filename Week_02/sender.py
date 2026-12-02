"""Build and transmit a bounded teaching message frame."""
import socket
from secrets import token_bytes

from cryptography.hazmat.primitives import hashes, serialisation
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

CONTEXT = b"nss-week02-v1"
LIMIT = 4096
OAEP = padding.OAEP(
    mgf=padding.MGF1(algorithm=hashes.SHA256()),
    algorithm=hashes.SHA256(),
    label=None,
)


def seal(encoded_public_key, message):
    public_key = serialisation.load_pem_public_key(encoded_public_key)
    key = AESGCM.generate_key(bit_length=256)
    nonce = token_bytes(12)
    wrapped = public_key.encrypt(key, OAEP)
    encrypted = AESGCM(key).encrypt(nonce, message, CONTEXT)
    body = wrapped + nonce + encrypted
    if len(body) > LIMIT:
        raise ValueError("message exceeds frame limit")
    return len(body).to_bytes(4, "big") + body


def send_frame(port, frame):
    with socket.create_connection(("127.0.0.1", port), timeout=3) as peer:
        peer.sendall(frame[:3])
        peer.sendall(frame[3:])
