# Contains machine-generated (synthetic) lines — learning project only, not for real data or money.
from myhash import sha256_hex_borrowed  # synthetic


def _hash_text_synthetic(text):  # synthetic
    return sha256_hex_borrowed(text)  # synthetic


def merkle_root_synthetic(records):  # synthetic
    if len(records) == 0:  # synthetic
        return _hash_text_synthetic("")  # synthetic

    level = []  # synthetic
    for record in records:  # synthetic
        level.append(_hash_text_synthetic(record))  # synthetic

    while len(level) > 1:  # synthetic
        if len(level) % 2 == 1:  # synthetic
            level.append(level[-1])  # synthetic

        next_level = []  # synthetic
        for i in range(0, len(level), 2):  # synthetic
            combined = level[i] + level[i + 1]  # synthetic
            next_level.append(_hash_text_synthetic(combined))  # synthetic
        level = next_level  # synthetic

    return level[0]  # synthetic


def get_merkle_proof_synthetic(records, index):  # synthetic
    level = []  # synthetic
    for record in records:  # synthetic
        level.append(_hash_text_synthetic(record))  # synthetic

    proof = []  # synthetic
    idx = index  # synthetic

    while len(level) > 1:  # synthetic
        if len(level) % 2 == 1:  # synthetic
            level.append(level[-1])  # synthetic

        if idx % 2 == 0:  # synthetic
            proof.append({"side": "right", "hash": level[idx + 1]})  # synthetic
        else:  # synthetic
            proof.append({"side": "left", "hash": level[idx - 1]})  # synthetic

        next_level = []  # synthetic
        for i in range(0, len(level), 2):  # synthetic
            combined = level[i] + level[i + 1]  # synthetic
            next_level.append(_hash_text_synthetic(combined))  # synthetic
        level = next_level  # synthetic
        idx = idx // 2  # synthetic

    return proof  # synthetic


def verify_merkle_proof_synthetic(record, proof, expected_root):  # synthetic
    current = _hash_text_synthetic(record)  # synthetic
    for step in proof:  # synthetic
        if step["side"] == "right":  # synthetic
            current = _hash_text_synthetic(current + step["hash"])  # synthetic
        else:  # synthetic
            current = _hash_text_synthetic(step["hash"] + current)  # synthetic
    return current == expected_root  # synthetic


if __name__ == "__main__":  # synthetic
    print("a, b:   ", merkle_root_synthetic(["a", "b"]))  # synthetic
    print("a, b, c:", merkle_root_synthetic(["a", "b", "c"]))  # synthetic
    root = merkle_root_synthetic(["a", "b", "c"])  # synthetic
    proof = get_merkle_proof_synthetic(["a", "b", "c"], 1)  # synthetic
    print("proof for 'b' valid:", verify_merkle_proof_synthetic("b", proof, root))  # synthetic
    print("proof for 'x' valid:", verify_merkle_proof_synthetic("x", proof, root))  # synthetic