def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def gcd(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
        return a
    return a


def extended_gcd(a: int, b: int) -> tuple[int, int, int]:
    if b == 0:
        return a, 1, 0
    g, x1, y1 = extended_gcd(b, a % b)
    x = y1
    y = x1 - (a // b) * y1
    return g, x, y


def modinv(a: int, m: int) -> int:
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        raise ValueError("No modular inverse.")
    return x % m


def generate_rsa_keys(p: int, q: int, e: int = 65537):
    if not (is_prime(p) and is_prime(q)):
        raise ValueError("p and q must be prime.")
    if p == q:
        raise ValueError("p and q must be different.")

    n = p * q
    phi = (p - 1) * (q - 1)

    # adjust e if needed
    def _gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    if _gcd(e, phi) != 1:
        e = 3
        while e < phi and _gcd(e, phi) != 1:
            e += 2
        if e >= phi:
            raise ValueError("Couldn't find a suitable public exponent.")

    d = modinv(e, phi)
    return (n, e), (n, d)


def rsa_encrypt_int(m: int, pub: tuple[int, int]) -> int:
    n, e = pub
    if not (0 <= m < n):
        raise ValueError("Message integer out of range.")
    return pow(m, e, n)


def rsa_decrypt_int(c: int, priv: tuple[int, int]) -> int:
    n, d = priv
    return pow(c, d, n)


if __name__ == "__main__":
    # classic small example primes
    p, q = 61, 53
    public_key, private_key = generate_rsa_keys(p, q)

    print("Public key :", public_key)
    print("Private key:", private_key)

    msg_int = 42
    cipher = rsa_encrypt_int(msg_int, public_key)
    plain = rsa_decrypt_int(cipher, private_key)

    print("Message    :", msg_int)
    print("Encrypted  :", cipher)
    print("Decrypted  :", plain)
