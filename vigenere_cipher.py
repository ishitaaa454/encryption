def _clean_key(key: str) -> str:
    cleaned = "".join(ch.lower() for ch in key if ch.isalpha())
    if not cleaned:
        raise ValueError("Key must contain at least one alphabetic character.")
    return cleaned


def vigenere_encrypt(text: str, key: str) -> str:
    key = _clean_key(key)
    result = []
    k_len = len(key)
    j = 0

    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            k = ord(key[j % k_len]) - ord("a")
            result.append(chr(base + (ord(ch) - base + k) % 26))
            j += 1
        else:
            result.append(ch)

    return "".join(result)


def vigenere_decrypt(text: str, key: str) -> str:
    key = _clean_key(key)
    result = []
    k_len = len(key)
    j = 0

    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            k = ord(key[j % k_len]) - ord("a")
            result.append(chr(base + (ord(ch) - base - k) % 26))
            j += 1
        else:
            result.append(ch)

    return "".join(result)


if __name__ == "__main__":
    msg = "Attack at dawn!"
    key = "lemon"

    enc = vigenere_encrypt(msg, key)
    dec = vigenere_decrypt(enc, key)

    print("Original :", msg)
    print("Key      :", key)
    print("Encrypted:", enc)
    print("Decrypted:", dec)
