# Blockchain Assignment 1

> Warning: This code is simplified and has not been audited. Never use it for real data or real money.

## Hash Algorithm
- SHA-256 (pure Python, no cryptographic libraries).

## Project Structure
- myhash.py — SHA-256 hash module (imported by all other modules). Contains borrowed code from https://github.com/keanemind/Python-SHA-256.
- merkle.py — Merkle tree and Merkle proof. Contains synthetic machine-generated lines (Gemini).
- storage.py — Blocks, genesis block, and shared chain.json storage. Contains suggested machine-generated lines (Gemini).
- mining.py — Simple Proof of Work (00 prefix). Contains generated lines (Gemini).
- verify.py — Full chain verification. Contains neural lines (Gemini).
- main.py — Console client interface (interface: automatic). Contains auto lines (Gemini).
- test_blockchain.py — Unit tests for hash, Merkle tree, mining, and verification. Contains [AI] lines (Gemini).
- PROMPTS.md — Log of AI prompts and external sources used.

## How to Run
Start one or more clients in separate terminals:
  python main.py Miner1
  python main.py Miner2

Run tests:
  python -m unittest test_blockchain.py

## Known Limits
- No accounts, signatures, keys, or balance validation.
- No networking or concurrent write locking between two miners clicking Mine at the exact same moment.
- PoW difficulty is fixed to two leading hex zeros (00).