
import hashlib

from message_serialization import serialize_message


def generate_transaction_hash(transaction):
    """
    Generate a SHA-256 hash of a transaction.
    """

    serialized_data = serialize_message(transaction)

    transaction_hash = hashlib.sha256(
        serialized_data
    ).hexdigest()

    return transaction_hash


if __name__ == "__main__":

    transaction = {
        "transaction_id": "TXN-001",
        "sender": "ORG-A",
        "receiver": "ORG-B",
        "amount_minor": 50000000,
        "currency": "INR",
        "action": "PURCHASE"
    }

    original_hash = generate_transaction_hash(transaction)

    print("Original transaction hash:")
    print(original_hash)

    # Simulate a change in transaction data
    modified_transaction = transaction.copy()
    modified_transaction["amount_minor"] = 60000000

    modified_hash = generate_transaction_hash(
        modified_transaction
    )

    print("\nModified transaction hash:")
    print(modified_hash)

    print("\nTransaction integrity check:")

    if original_hash == modified_hash:
        print("Transaction data is unchanged.")
    else:
        print("WARNING: Transaction data has been modified!")


#run - python transaction_hashing.py