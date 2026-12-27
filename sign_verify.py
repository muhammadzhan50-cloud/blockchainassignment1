from crypto_rsa import generate_keys, mod_exp
from myhash import generate_hash_borrowed


def hash_message(message):
    if isinstance(message, str):
        raw = bytearray(message.encode("utf-8"))
    elif isinstance(message, (bytes, bytearray)):
        raw = bytearray(message)
    else:
        raise TypeError("message must be str, bytes, or bytearray")

    digest = generate_hash_borrowed(raw)
    return bytes(digest)


def message_to_digest_int(message, modulus):
    if modulus <= 1:
        raise ValueError("Invalid RSA modulus")
    digest_int = int.from_bytes(hash_message(message), "big")
    return digest_int % modulus


def sign_message(message, private_key):
    d, n = private_key
    digest_int = message_to_digest_int(message, n)
    return mod_exp(digest_int, d, n)


def verify_signature(message, signature, public_key):
    e, n = public_key
    if not (0 <= signature < n):
        return False
    expected = message_to_digest_int(message, n)
    recovered = mod_exp(signature, e, n)
    return recovered == expected


if __name__ == "__main__":
    pub_a, priv_a = generate_keys(bits=512)
    pub_b, _ = generate_keys(bits=512)

    msg = "Alice sends 10 coins to Bob"
    sig = sign_message(msg, priv_a)

    assert verify_signature(msg, sig, pub_a) is True
    assert verify_signature("Alice sends 20 coins to Bob", sig, pub_a) is False
    assert verify_signature(msg, sig, pub_b) is False
    print("OK: signature verified and tampered cases rejected")