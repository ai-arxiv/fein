import json


MAX_MESSAGE_SIZE = 65536

FIELDS = {
    "transaction_id",
    "sender",
    "receiver",
    "amount_minor",
    "currency",
    "action"
}


# Validate transaction structure
def validate_transaction(transaction):

    if not isinstance(transaction, dict) or set(transaction) != FIELDS:
        raise ValueError("Invalid transaction fields")

    # Validate text fields
    for field in FIELDS - {"amount_minor"}:

        value = transaction[field]

        if not isinstance(value, str) or not value.strip():
            raise ValueError(f"Invalid {field}")

    # Validate transaction amount
    amount = transaction["amount_minor"]

    if type(amount) is not int or not 0 < amount <= 2**53 - 1:
        raise ValueError("Invalid amount_minor")

    # Validate currency format
    currency = transaction["currency"]

    if (
        len(currency) != 3
        or not currency.isascii()
        or not currency.isalpha()
        or not currency.isupper()
    ):
        raise ValueError("Invalid currency format")


# Convert transaction into consistent JSON bytes
def serialize_message(transaction):

    validate_transaction(transaction)

    data = json.dumps(
        transaction,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False
    ).encode("utf-8")

    if len(data) > MAX_MESSAGE_SIZE:
        raise ValueError("Message too large")

    return data


# Prevent duplicate JSON keys
def unique_keys(pairs):

    result = {}

    for key, value in pairs:

        if key in result:
            raise ValueError("Duplicate JSON key")

        result[key] = value

    return result


# Convert JSON bytes back into a transaction
def deserialize_message(message):

    if not isinstance(message, bytes) or len(message) > MAX_MESSAGE_SIZE:
        raise ValueError("Invalid message type or size")

    try:

        transaction = json.loads(
            message.decode("utf-8"),
            object_pairs_hook=unique_keys
        )

    except RecursionError as exc:

        raise ValueError("Message nested too deeply") from exc

    serialize_message(transaction)

    return transaction


if __name__ == "__main__":

    transaction = {
        "transaction_id": "TXN-001",
        "sender": "ORG-A",
        "receiver": "ORG-B",
        "amount_minor": 50000000,
        "currency": "INR",
        "action": "PURCHASE"
    }

    data = serialize_message(transaction)

    print("Serialized transaction:", data)

    print("Round trip successful:",
          deserialize_message(data) == transaction)