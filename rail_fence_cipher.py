def rail_fence_encrypt(text: str, rails: int) -> str:
    if rails < 2 or rails >= len(text):
        return text

    fence = [[] for _ in range(rails)]
    rail = 0
    direction = 1

    for ch in text:
        fence[rail].append(ch)
        rail += direction
        if rail == 0 or rail == rails - 1:
            direction *= -1

    return "".join("".join(row) for row in fence)


def rail_fence_decrypt(cipher: str, rails: int) -> str:
    if rails < 2 or rails >= len(cipher):
        return cipher

    pattern = list(range(rails)) + list(range(rails - 2, 0, -1))
    pattern_len = len(pattern)

    counts = [0] * rails
    for i in range(len(cipher)):
        r = pattern[i % pattern_len]
        counts[r] += 1

    rows = []
    idx = 0
    for r in range(rails):
        rows.append(list(cipher[idx : idx + counts[r]]))
        idx += counts[r]

    result = []
    rail_indices = [0] * rails
    for i in range(len(cipher)):
        r = pattern[i % pattern_len]
        result.append(rows[r][rail_indices[r]])
        rail_indices[r] += 1

    return "".join(result)


if __name__ == "__main__":
    msg = "WE ARE DISCOVERED. FLEE AT ONCE"
    rails = 3

    enc = rail_fence_encrypt(msg, rails)
    dec = rail_fence_decrypt(enc, rails)

    print("Original :", msg)
    print("Rails    :", rails)
    print("Encrypted:", enc)
    print("Decrypted:", dec)
