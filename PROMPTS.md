# Prompts and External Sources

## External Code Source
- Task 1 (myhash.py): SHA-256 pure Python code borrowed from https://github.com/keanemind/Python-SHA-256 (adapted to UTF-8 and added test vectors + avalanche demo).

## AI Assistant Usage (Gemini)
- Helped explain project setup, Git/GitHub commands, and assignment structure.
- Generated marked code for:
  - Task 2 (merkle.py): synthetic (merkle_root_synthetic, Merkle proof)
  - Task 3 (storage.py): suggested (blocks, genesis block, chain.json)
  - Task 4 (mining.py): generated (Proof of Work mining, gen_ prefix)
  - Task 5 (verify.py): neural (chain verification checks)
  - Task 6 (main.py): auto (console menu interface)
  - Tests (test_blockchain.py): [AI] (unit tests)
- Assignment 2 setup: discussed branch strategy, .gitignore, and importing myhash.py / merkle.py.

- Task 1 (crypto_rsa.py): generated and revised RSA, mod_exp, egcd, mod_inv, and Miller-Rabin implementation without prohibited built-ins; manual review required before defense.

- Task 2 (sign_verify.py): generated digital signature and verification module using custom RSA (crypto_rsa.py) and myhash.py; manual review required before defense.
