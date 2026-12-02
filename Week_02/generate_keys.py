"""Generate a recipient key pair and serialise its shareable public key."""
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa


def generate_key_pair():
    private_key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    encoded_public_key = private_key.public_key().public_bytes(
        serialisation.Encoding.PEM,
        serialisation.PublicFormat.SubjectPublicKeyInfo,
    )
    return private_key, encoded_public_key
