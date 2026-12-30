from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey
)

from cryptography.hazmat.primitives.asymmetric.mldsa import (
    MLDSA65PrivateKey
)


# Classical key generation
def generate_ed25519_keys():

    private_key = Ed25519PrivateKey.generate()

    return private_key, private_key.public_key()


# Post-quantum key generation
def generate_pqc_keys():

    private_key = MLDSA65PrivateKey.generate()

    return private_key, private_key.public_key()


if __name__ == "__main__":

    ed_private, ed_public = generate_ed25519_keys()

    pqc_private, pqc_public = generate_pqc_keys()

    print("Ed25519 public key:",
          len(ed_public.public_bytes_raw()), "bytes")

    print("ML-DSA-65 public key:",
          len(pqc_public.public_bytes_raw()), "bytes")