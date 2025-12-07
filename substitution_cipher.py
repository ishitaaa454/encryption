import string
import random


def generate_substitution_key(seed: int | None = None) -> str:
    alphabet = list(string.ascii_lowercase)
    if seed is not None:
        random.seed(seed)
    shuffled = alphabet[:]
    random.shuffle(shuffled)
    return "".join(shuffled)


def _build_maps(key: str):
    alphabet = string.ascii_lowercase
    if len(key) != 26 or set(key) != set(alphabet):
        raise ValueError("Key must be a permutation of a-z.")
    enc_map = {a: b for a, b in zip(alphabet, key)}
    dec_map = {b: a for a, b in zip(alphabet, key)}
    return enc_map, dec_map


def substitution_encrypt(text: str, key: str) -> str:
    enc_map, _ = _build_maps(key)
    result = []

    for ch in text:
        if ch.isalpha():
            upper = ch.isupper()
            mapped = enc_map[ch.lower()]
            result.append(mapped.upper() if upper else mapped)
        else:
            result.append(ch)

    return "".join(result)


def substitution_decrypt(text: str, key: str) -> str:
    _, dec_map = _build_maps(key)
    result = []

    for ch in text:
        if ch.isalpha():
            upper = ch.isupper()
            mapped = dec_map[ch.lower()]
            result.append(mapped.upper() if upper else mapped)
        else:
            result.append(ch)

    return "".join(result)


if __name__ == "__main__":
    key = generate_substitution_key(seed=42)
    msg = "Hello World"

    enc = substitution_encrypt(msg, key)
    dec = substitution_decrypt(enc, key)

    print("Key      :", key)
    print("Original :", msg)
    print("Encrypted:", enc)
    print("Decrypted:", dec)
