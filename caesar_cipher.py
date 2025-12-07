import string

def caesar_encrypt(text: str, shift: int) -> str:
    result = []
    shift = shift % 26
    for ch in text:
        if ch.isalpha():
            base = ord("A") if ch.isupper() else ord("a")
            result.append(chr(base + (ord(ch) - base + shift) % 26))
        else:
            result.append(ch)
    return "".join(result)


def caesar_decrypt(text: str, shift: int) -> str:
    return caesar_encrypt(text, -shift)


if __name__ == "__main__":
    msg = "Hello, World!"
    s = 3

    enc = caesar_encrypt(msg, s)
    dec = caesar_decrypt(enc, s)

    print("Original :", msg)
    print("Encrypted:", enc)
    print("Decrypted:", dec)
