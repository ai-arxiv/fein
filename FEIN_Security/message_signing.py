import base64

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey
)

from cryptography.hazmat.primitives.asymmetric.mldsa import (
    MLDSA65PrivateKey
)

from key_generation import (
    generate_ed25519_keys,
    generate_pqc_keys
)

from message_serialization import serialize_message


SIGNING_PREFIX = b"FEIN:transaction:v1\x00"


# Prepare transaction bytes for signing
def prepare_signing_message(transaction):

    return SIGNING_PREFIX + serialize_message(transaction)


# Classical digital signature
def sign_ed25519(private_key, message):

    if not isinstance(private_key, Ed25519PrivateKey):
        raise TypeError("Expected an Ed25519 private key")

    return private_key.sign(message)


# Post-quantum digital signature
def sign_pqc(private_key, message):

    if not isinstance(private_key, MLDSA65PrivateKey):
        raise TypeError("Expected an ML-DSA-65 private key")

    return private_key.sign(message)


# Generate both signatures
def sign_transaction(transaction, ed_private, pqc_private):

    message = prepare_signing_message(transaction)

    return {

        "ed25519_signature": base64.b64encode(
            sign_ed25519(ed_private, message)
        ).decode("ascii"),

        "pqc_signature": base64.b64encode(
            sign_pqc(pqc_private, message)
        ).decode("ascii")

    }


if __name__ == "__main__":

    ed_private, _ = generate_ed25519_keys()

    pqc_private, _ = generate_pqc_keys()

    transaction = {
        "transaction_id": "TXN-001",
        "sender": "ORG-A",
        "receiver": "ORG-B",
        "amount_minor": 50000000,
        "currency": "INR",
        "action": "PURCHASE"
    }

    signatures = sign_transaction(
        transaction,
        ed_private,
        pqc_private
    )

    print("Transaction signed successfully.")

    print(
        "Ed25519 signature:",
        len(base64.b64decode(signatures["ed25519_signature"])),
        "bytes"
    )

    print(
        "ML-DSA-65 signature:",
        len(base64.b64decode(signatures["pqc_signature"])),
        "bytes"
    )