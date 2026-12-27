import secrets


def mod_exp(base, exp, mod):
    result = 1
    base = base % mod
    while exp > 0:
        if exp & 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp >>= 1
    return result


def egcd(a, b):
    old_r, r = a, b
    old_s, s = 1, 0
    old_t, t = 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    return old_r, old_s, old_t


def mod_inv(a, m):
    g, x, _ = egcd(a, m)
    if g != 1:
        raise ValueError("No modular inverse")
    return x % m


def is_prime_mr(n, rounds=12):
    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False

    small_primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
    for p in small_primes:
        if n == p:
            return True
        if n % p == 0:
            return False

    d = n - 1
    r = 0
    while d % 2 == 0:
        d //= 2
        r += 1

    for _ in range(rounds):
        a = secrets.randbelow(n - 3) + 2
        x = mod_exp(a, d, n)
        if x == 1 or x == n - 1:
            continue
        composite = True
        for _ in range(r - 1):
            x = mod_exp(x, 2, n)
            if x == n - 1:
                composite = False
                break
        if composite:
            return False
    return True


def generate_prime(bits):
    if bits < 4:
        raise ValueError("bits must be at least 4")
    while True:
        candidate = secrets.randbits(bits)
        candidate |= (1 << (bits - 1)) | 1
        if is_prime_mr(candidate):
            return candidate


def generate_keys(bits=512, e=65537):
    if bits < 16:
        raise ValueError("bits must be at least 16")
    half = bits // 2
    while True:
        p = generate_prime(half)
        q = generate_prime(bits - half)
        if p == q:
            continue
        n = p * q
        phi = (p - 1) * (q - 1)
        g, _, _ = egcd(e, phi)
        if g != 1:
            continue
        d = mod_inv(e, phi)
        return (e, n), (d, n)


def encrypt_int(m, public_key):
    e, n = public_key
    if not (0 <= m < n):
        raise ValueError("Message integer out of range")
    return mod_exp(m, e, n)


def decrypt_int(c, private_key):
    d, n = private_key
    if not (0 <= c < n):
        raise ValueError("Ciphertext integer out of range")
    return mod_exp(c, d, n)


def text_to_int(text, encoding="utf-8"):
    raw = text.encode(encoding)
    return int.from_bytes(raw, "big")


def int_to_text(value, encoding="utf-8"):
    length = (value.bit_length() + 7) // 8
    raw = value.to_bytes(length, "big") if length > 0 else b""
    return raw.decode(encoding)


def encrypt_text(text, public_key):
    m = text_to_int(text)
    _, n = public_key
    if m >= n:
        raise ValueError("Text is too large for current RSA modulus")
    return encrypt_int(m, public_key)


def decrypt_text(ciphertext, private_key):
    m = decrypt_int(ciphertext, private_key)
    return int_to_text(m)


if __name__ == "__main__":
    sample_pub = (17, 3233)
    sample_priv = (2753, 3233)
    c_sample = encrypt_int(65, sample_pub)
    m_sample = decrypt_int(c_sample, sample_priv)
    assert c_sample == 2790 and m_sample == 65

    pub, priv = generate_keys(bits=512)
    cipher = encrypt_text("Hello Blockchain", pub)
    plain = decrypt_text(cipher, priv)
    assert plain == "Hello Blockchain"
    print("OK:", c_sample, plain)