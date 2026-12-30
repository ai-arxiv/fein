import base64
import json
import unittest

from key_generation import (
    generate_ed25519_keys,
    generate_pqc_keys
)

from fein_security import (
    secure_transaction,
    verify_secured_transaction
)

from message_serialization import (
    serialize_message,
    deserialize_message
)

from transaction_hashing import generate_transaction_hash


class TestFEINSecurity(unittest.TestCase):

    def setUp(self):

        self.ed_private, self.ed_public = generate_ed25519_keys()

        self.pqc_private, self.pqc_public = generate_pqc_keys()

        self.transaction = {
            "transaction_id": "TXN-001",
            "sender": "ORG-A",
            "receiver": "ORG-B",
            "amount_minor": 50000000,
            "currency": "INR",
            "action": "PURCHASE"
        }

        self.secured = secure_transaction(
            self.transaction,
            self.ed_private,
            self.pqc_private
        )


    def verify(self):

        return verify_secured_transaction(
            self.secured,
            self.ed_public,
            self.pqc_public
        )


    # Test 1: Valid transaction
    def test_valid_transaction(self):

        self.assertTrue(self.verify())


    # Test 2: Transaction tampering
    def test_tampered_transaction(self):

        self.secured["transaction"]["amount_minor"] = 60000000

        self.assertFalse(self.verify())


    # Test 3: Invalid classical signature
    def test_invalid_ed25519_signature(self):

        self.secured["signatures"]["ed25519_signature"] = (
            base64.b64encode(bytes(64)).decode("ascii")
        )

        self.assertFalse(self.verify())


    # Test 4: Invalid post-quantum signature
    def test_invalid_pqc_signature(self):

        self.secured["signatures"]["pqc_signature"] = (
            base64.b64encode(bytes(3309)).decode("ascii")
        )

        self.assertFalse(self.verify())


    # Test 5: Correct signature sizes
    def test_signature_sizes(self):

        signatures = self.secured["signatures"]

        self.assertEqual(
            len(base64.b64decode(signatures["ed25519_signature"])),
            64
        )

        self.assertEqual(
            len(base64.b64decode(signatures["pqc_signature"])),
            3309
        )


    # Test 6: Incorrect Ed25519 key
    def test_wrong_ed25519_key(self):

        _, self.ed_public = generate_ed25519_keys()

        self.assertFalse(self.verify())


    # Test 7: Incorrect ML-DSA-65 key
    def test_wrong_pqc_key(self):

        _, self.pqc_public = generate_pqc_keys()

        self.assertFalse(self.verify())


    # Test 8: Missing signature
    def test_missing_signature(self):

        del self.secured["signatures"]["pqc_signature"]

        self.assertFalse(self.verify())


    # Test 9: Incorrect cryptographic algorithm
    def test_wrong_algorithm(self):

        self.pqc_public = self.ed_public

        self.assertFalse(self.verify())

        with self.assertRaises(TypeError):

            secure_transaction(
                self.transaction,
                self.ed_private,
                self.ed_private
            )


    # Test 10: Invalid transaction amount
    def test_invalid_amount(self):

        self.transaction["amount_minor"] = -100

        with self.assertRaises(ValueError):

            secure_transaction(
                self.transaction,
                self.ed_private,
                self.pqc_private
            )


    # Test 11: Invalid Base64 signature
    def test_invalid_base64(self):

        self.secured["signatures"]["ed25519_signature"] = "!" * 88

        self.assertFalse(self.verify())


    # Test 12: Deterministic serialization
    def test_deterministic_serialization(self):

        reordered = dict(
            reversed(list(self.transaction.items()))
        )

        self.assertEqual(
            serialize_message(self.transaction),
            serialize_message(reordered)
        )


    # Test 13: Duplicate JSON keys
    def test_duplicate_json_keys(self):

        data = serialize_message(self.transaction)

        duplicate = data[:-1] + b',"amount_minor":200}'

        with self.assertRaisesRegex(
            ValueError,
            "Duplicate JSON key"
        ):

            deserialize_message(duplicate)


    # Test 14: JSON transmission compatibility
    def test_json_round_trip(self):

        self.secured = json.loads(
            json.dumps(self.secured)
        )

        self.assertTrue(self.verify())


    # Test 15: SHA-256 hash change detection
    def test_hash_changes(self):

        original = generate_transaction_hash(self.transaction)

        self.transaction["amount_minor"] += 1

        self.assertNotEqual(
            original,
            generate_transaction_hash(self.transaction)
        )


if __name__ == "__main__":

    unittest.main(verbosity=2)