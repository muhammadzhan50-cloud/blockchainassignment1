"""This Python module is an implementation of the SHA-256 algorithm.
From https://github.com/keanemind/Python-SHA-256
Contains borrowed code — learning project only, not for real data or money."""

K_BORROWED = [  # borrowed
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5,  # borrowed
    0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,  # borrowed
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da,  # borrowed
    0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,  # borrowed
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85,  # borrowed
    0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,  # borrowed
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3,  # borrowed
    0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2  # borrowed
]  # borrowed

def generate_hash_borrowed(message: bytearray) -> bytearray:  # borrowed
    if isinstance(message, str):  # borrowed
        message = bytearray(message, 'utf-8')  # borrowed
    elif isinstance(message, bytes):  # borrowed
        message = bytearray(message)  # borrowed
    elif not isinstance(message, bytearray):  # borrowed
        raise TypeError  # borrowed

    length = len(message) * 8  # borrowed
    message.append(0x80)  # borrowed
    while (len(message) * 8 + 64) % 512 != 0:  # borrowed
        message.append(0x00)  # borrowed

    message += length.to_bytes(8, 'big')  # borrowed
    assert (len(message) * 8) % 512 == 0, "Padding did not complete properly!"  # borrowed

    blocks = []  # borrowed
    for i in range(0, len(message), 64):  # borrowed
        blocks.append(message[i:i+64])  # borrowed

    h0 = 0x6a09e667  # borrowed
    h1 = 0xbb67ae85  # borrowed
    h2 = 0x3c6ef372  # borrowed
    h3 = 0xa54ff53a  # borrowed
    h4 = 0x510e527f  # borrowed
    h5 = 0x9b05688c  # borrowed
    h6 = 0x1f83d9ab  # borrowed
    h7 = 0x5be0cd19  # borrowed

    for message_block in blocks:  # borrowed
        message_schedule = []  # borrowed
        for t in range(0, 64):  # borrowed
            if t <= 15:  # borrowed
                message_schedule.append(bytes(message_block[t*4:(t*4)+4]))  # borrowed
            else:  # borrowed
                term1 = _sigma1_borrowed(int.from_bytes(message_schedule[t-2], 'big'))  # borrowed
                term2 = int.from_bytes(message_schedule[t-7], 'big')  # borrowed
                term3 = _sigma0_borrowed(int.from_bytes(message_schedule[t-15], 'big'))  # borrowed
                term4 = int.from_bytes(message_schedule[t-16], 'big')  # borrowed
                schedule = ((term1 + term2 + term3 + term4) % 2**32).to_bytes(4, 'big')  # borrowed
                message_schedule.append(schedule)  # borrowed

        assert len(message_schedule) == 64  # borrowed

        a = h0  # borrowed
        b = h1  # borrowed
        c = h2  # borrowed
        d = h3  # borrowed
        e = h4  # borrowed
        f = h5  # borrowed
        g = h6  # borrowed
        h = h7  # borrowed

        for t in range(64):  # borrowed
            t1 = ((h + _capsigma1_borrowed(e) + _ch_borrowed(e, f, g) + K_BORROWED[t] +  # borrowed
                   int.from_bytes(message_schedule[t], 'big')) % 2**32)  # borrowed
            t2 = (_capsigma0_borrowed(a) + _maj_borrowed(a, b, c)) % 2**32  # borrowed

            h = g  # borrowed
            g = f  # borrowed
            f = e  # borrowed
            e = (d + t1) % 2**32  # borrowed
            d = c  # borrowed
            c = b  # borrowed
            b = a  # borrowed
            a = (t1 + t2) % 2**32  # borrowed

        h0 = (h0 + a) % 2**32  # borrowed
        h1 = (h1 + b) % 2**32  # borrowed
        h2 = (h2 + c) % 2**32  # borrowed
        h3 = (h3 + d) % 2**32  # borrowed
        h4 = (h4 + e) % 2**32  # borrowed
        h5 = (h5 + f) % 2**32  # borrowed
        h6 = (h6 + g) % 2**32  # borrowed
        h7 = (h7 + h) % 2**32  # borrowed

    return ((h0).to_bytes(4, 'big') + (h1).to_bytes(4, 'big') +  # borrowed
            (h2).to_bytes(4, 'big') + (h3).to_bytes(4, 'big') +  # borrowed
            (h4).to_bytes(4, 'big') + (h5).to_bytes(4, 'big') +  # borrowed
            (h6).to_bytes(4, 'big') + (h7).to_bytes(4, 'big'))  # borrowed

def sha256_hex_borrowed(text) -> str:  # borrowed
    return generate_hash_borrowed(text).hex()  # borrowed

def _sigma0_borrowed(num: int):  # borrowed
    return _rotate_right_borrowed(num, 7) ^ _rotate_right_borrowed(num, 18) ^ (num >> 3)  # borrowed

def _sigma1_borrowed(num: int):  # borrowed
    return _rotate_right_borrowed(num, 17) ^ _rotate_right_borrowed(num, 19) ^ (num >> 10)  # borrowed

def _capsigma0_borrowed(num: int):  # borrowed
    return _rotate_right_borrowed(num, 2) ^ _rotate_right_borrowed(num, 13) ^ _rotate_right_borrowed(num, 22)  # borrowed

def _capsigma1_borrowed(num: int):  # borrowed
    return _rotate_right_borrowed(num, 6) ^ _rotate_right_borrowed(num, 11) ^ _rotate_right_borrowed(num, 25)  # borrowed

def _ch_borrowed(x: int, y: int, z: int):  # borrowed
    return (x & y) ^ (~x & z)  # borrowed

def _maj_borrowed(x: int, y: int, z: int):  # borrowed
    return (x & y) ^ (x & z) ^ (y & z)  # borrowed

def _rotate_right_borrowed(num: int, shift: int, size: int = 32):  # borrowed
    return (num >> shift) | (num << size - shift)  # borrowed

if __name__ == "__main__":  # borrowed
    print("empty:", sha256_hex_borrowed(""))  # borrowed
    print("abc:  ", sha256_hex_borrowed("abc"))  # borrowed
    h1 = int(sha256_hex_borrowed("abc"), 16)  # borrowed
    h2 = int(sha256_hex_borrowed("abd"), 16)  # borrowed
    print("Avalanche changed bits:", bin(h1 ^ h2).count("1"), "/ 256")  # borrowed