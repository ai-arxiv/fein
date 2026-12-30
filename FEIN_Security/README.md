# FEIN — Transaction Security Module

### Agentic AI Security and Institutional Trust Infrastructure

**Week 1: Classical and Post-Quantum Cryptography**

## Overview

FEIN is an organizational simulation platform designed to facilitate secure communication, transaction coordination and verification between autonomous AI agents representing different institutions.

This module provides the cryptographic foundation of the Institutional Trust Layer. It implements classical and post-quantum digital signatures to ensure transaction integrity, message authenticity relative to trusted signing keys and tampering detection.

The implementation combines Ed25519 and ML-DSA-65 digital signatures with deterministic JSON serialization and SHA-256 hashing.

## Objectives

- Generate classical and post-quantum cryptographic key pairs.
- Maintain consistent transaction message representation.
- Ensure transaction integrity through cryptographic hashing.
- Generate and verify digital signatures.
- Detect unauthorized modifications to transaction messages.
- Evaluate cryptographic security through automated testing.
- Establish a foundation for secure institutional communication.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Security module implementation |
| Cryptography | Standard cryptographic library |
| Ed25519 | Classical digital signatures |
| ML-DSA-65 | Post-quantum digital signatures |
| SHA-256 | Transaction hashing |
| JSON | Transaction serialization |
| Base64 | JSON-compatible signature encoding |
| Unittest | Automated security testing |

## Implemented Features

- Classical cryptographic key generation
- Post-quantum cryptographic key generation
- Deterministic JSON serialization
- Basic transaction structure validation
- SHA-256 transaction hashing
- Dual digital message signing
- Digital signature verification
- Transaction tampering detection
- Cryptographic key-type validation
- Base64 signature encoding and validation
- Automated security testing

## Project Structure

```text
FEIN_Security/
├── key_generation.py
├── message_serialization.py
├── transaction_hashing.py
├── message_signing.py
├── fein_security.py
├── test_security.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Module Description

| File | Description |
|---|---|
| `key_generation.py` | Generates Ed25519 and ML-DSA-65 public and private key pairs. |
| `message_serialization.py` | Validates transaction fields and converts them into deterministic JSON bytes. |
| `transaction_hashing.py` | Generates SHA-256 hashes for transaction integrity comparison. |
| `message_signing.py` | Generates classical and post-quantum digital signatures. |
| `fein_security.py` | Integrates transaction signing and dual-signature verification. |
| `test_security.py` | Performs automated cryptographic and transaction security tests. |
| `requirements.txt` | Defines project dependencies. |

## System Workflow

```text
Institutional Agent A
        |
        v
Transaction Creation
        |
        v
Transaction Validation
        |
        v
Deterministic JSON Serialization
        |
        v
Ed25519 + ML-DSA-65 Signing
        |
        v
Secured Transaction
        |
        v
Institutional Agent B
        |
        v
Dual Signature Verification
        |
        v
Cryptographic Acceptance or Rejection
```

The SHA-256 hashing module operates as an independent transaction fingerprinting utility.

Institutional communication is currently simulated locally. Network-based communication is planned for subsequent implementation milestones.

## Cryptographic Architecture

The module implements two complementary digital signature algorithms:

### Classical Cryptography — Ed25519

Ed25519 provides efficient digital signature generation and verification using elliptic curve cryptography.

### Post-Quantum Cryptography — ML-DSA-65

ML-DSA-65 is a lattice-based digital signature algorithm designed to resist attacks from both classical and quantum computers.

### Dual Signature Verification

Each transaction is signed independently using both algorithms.

| Ed25519 | ML-DSA-65 | Verification Result |
|---|---|---|
| Valid | Valid | Accepted |
| Valid | Invalid | Rejected |
| Invalid | Valid | Rejected |
| Invalid | Invalid | Rejected |

A transaction passes cryptographic verification only when both digital signatures are valid.

Both signatures cover the same deterministic transaction bytes using the FEIN-specific signing prefix.

Signatures are encoded using standard Base64 to support JSON serialization. Base64 does not provide encryption.

## Cryptographic Comparison

| Parameter | Ed25519 | ML-DSA-65 |
|---|---|---|
| Cryptography type | Classical | Post-quantum |
| Mathematical foundation | Elliptic curves | Module lattices |
| Raw public key size | 32 bytes | 1952 bytes |
| Raw signature size | 64 bytes | 3309 bytes |
| Designed for quantum resistance | No | Yes |

## Example Transaction

```json
{
    "transaction_id": "TXN-001",
    "sender": "ORG-A",
    "receiver": "ORG-B",
    "amount_minor": 50000000,
    "currency": "INR",
    "action": "PURCHASE"
}
```

Transaction amounts are represented as integers in minor currency units to avoid floating-point precision issues.

The current transaction structure is provisional and will require alignment with the FEIN Transaction Control Block (TCB) before system integration.

## Installation

### Prerequisites

- Python 3.12 or a compatible newer version
- Cryptography library supporting ML-DSA-65
- Visual Studio Code (optional)

### Create a Virtual Environment

```powershell
py -m venv .venv
```

### Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### Required Dependency

```text
cryptography>=50.0.0
```

## Execution

### Key Generation

```bash
python key_generation.py
```

### Message Serialization

```bash
python message_serialization.py
```

### Transaction Hashing

```bash
python transaction_hashing.py
```

### Message Signing

```bash
python message_signing.py
```

### Automated Security Testing

```bash
python test_security.py
```

Alternatively, the test suite can be executed using:

```bash
python -m unittest test_security -v
```

## Security Test Cases

| Test | Description |
|---|---|
| Valid Transaction | Verifies a correctly signed transaction. |
| Tampered Transaction | Detects modifications to transaction data. |
| Invalid Ed25519 Signature | Rejects an invalid classical signature. |
| Invalid PQC Signature | Rejects an invalid post-quantum signature. |
| Signature Size | Validates expected signature lengths. |
| Wrong Ed25519 Key | Rejects an incorrect classical public key. |
| Wrong PQC Key | Rejects an incorrect post-quantum public key. |
| Missing Signature | Rejects incomplete signature data. |
| Incorrect Algorithm | Rejects incorrect cryptographic key types. |
| Invalid Amount | Rejects invalid transaction amounts. |
| Invalid Base64 | Rejects incorrectly encoded signatures. |
| Deterministic Serialization | Ensures consistent transaction representation. |
| Duplicate JSON Keys | Rejects duplicate transaction fields during parsing. |
| JSON Compatibility | Verifies serialization and recovery of secured transactions. |
| Hash Integrity | Detects changes in transaction fingerprints. |

### Expected Test Output

```text
Ran 15 tests

OK
```

The revised implementation passed all 15 automated tests in a reference environment using Python 3.12 and cryptography 50.0.0.

## Implementation Roadmap

| Week | Implementation | Status |
|---|---|---|
| Week 1 | Cryptographic message signing and verification library | Implemented |
| Week 2 | TLS, mTLS and PKI-based institutional communication | Planned |
| Week 3 | OAuth, RBAC, ABAC and authorization gateway | Planned |
| Week 4 | Agent security and permission enforcement | Planned |
| Week 5 | Threat modelling, replay protection and security testing | Planned |
| Week 6 | Agent red teaming, audit logging and integrated evaluation | Planned |

Performance benchmarking of classical and post-quantum cryptographic operations is an optional follow-up to Week 1.

## Contribution

**Division:** Agentic AI Security and Institutional Trust Infrastructure

**Contributor:** Samruddhi

The current milestone establishes a reusable cryptographic message signing and verification library for FEIN.

This module is intended to support future integration with institutional authentication, secure agent communication, delegated authorization, policy enforcement and the FEIN Core Runtime.

## Project Status

Week 1 — Classical and Post-Quantum Cryptographic Security Foundation implemented.
