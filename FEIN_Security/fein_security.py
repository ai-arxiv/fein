import base64

from copy import deepcopy

from cryptography.exceptions import InvalidSignature

from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PublicKey
)

from cryptography.hazmat.primitives.asymmetric.mldsa import (
    MLDSA65PublicKey
)

from message_signing import (
    sign_transaction,
    prepare_signing_message
)


# Create a secured transaction
def secure_transaction(transaction, ed_private, pqc_private):

    transaction = deepcopy(transaction)

    signatures = sign_transaction(
        transaction,
        ed_private,
        pqc_private
    )

    return {
        "transaction": transaction,
        "signatures": signatures
    }


# Convert Base64 signature back into bytes
def decode_signature(signature, expected_size):

    expected_text_size = 4 * ((expected_size + 2) // 3)

    if (
        not isinstance(signature, str)
        or len(signature) != expected_text_size
    ):
        raise ValueError("Invalid signature format")

    raw_signature = base64.b64decode(
        signature,
        validate=True
    )

    if len(raw_signature) != expected_size:
        raise ValueError("Invalid signature size")

    if base64.b64encode(raw_signature).decode("ascii") != signature:
        raise ValueError("Non-canonical Base64")

    return raw_signature


# Verify both signatures
def verify_secured_transaction(
    secured_transaction,
    ed_public,
    pqc_public
):

    # Validate public key algorithms
    if not isinstance(ed_public, Ed25519PublicKey):
        return False

    if not isinstance(pqc_public, MLDSA65PublicKey):
        return False

    try:

        if (
            not isinstance(secured_transaction, dict)
            or set(secured_transaction) != {"transaction", "signatures"}
        ):
            return False

        transaction = secured_transaction["transaction"]

        signatures = secured_transaction["signatures"]

        if (
            not isinstance(signatures, dict)
            or set(signatures) != {
                "ed25519_signature",
                "pqc_signature"
            }
        ):
            return False

        message = prepare_signing_message(transaction)

        # Decode classical signature
        ed_signature = decode_signature(
            signatures["ed25519_signature"],
            64
        )

        # Decode post-quantum signature
        pqc_signature = decode_signature(
            signatures["pqc_signature"],
            3309
        )

        # Verify classical signature
        ed_public.verify(ed_signature, message)

        # Verify post-quantum signature
        pqc_public.verify(pqc_signature, message)

        return True

    except (
        InvalidSignature,
        KeyError,
        TypeError,
        ValueError
    ):

        return False