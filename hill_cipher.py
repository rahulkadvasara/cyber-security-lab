# Hill
def get_key_matrix(key):
    key = key.upper()
    n = len(key)
    r = int(n ** 0.5)

    k = [[0]*r for _ in range(r)]
    idx = 0

    for i in range(r):
        for j in range(r):
            k[i][j] = ord(key[idx]) - 65
            idx += 1

    return k, r


def prepare_text(text, r):
    text = text.upper()
    while len(text) % r != 0:
        text += 'X'
    return text


# 🔐 Encryption
def enc(pt, key):
    k, r = get_key_matrix(key)
    pt = prepare_text(pt, r)
    ct = ""

    for idx in range(0, len(pt), r):
        block = [ord(pt[idx+i]) - 65 for i in range(r)]
        res = [0]*r

        for i in range(r):
            for j in range(r):
                res[i] += k[i][j] * block[j]

        for i in range(r):
            ct += chr((res[i] % 26) + 65)

    return ct


# 🔑 Modular inverse helper
def mod_inv(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return -1


# 🔁 Matrix inverse (only for 2x2 for simplicity - exam friendly)
def inverse_key_matrix(k):
    det = (k[0][0]*k[1][1] - k[0][1]*k[1][0]) % 26
    inv_det = mod_inv(det, 26)

    if inv_det == -1:
        print("Key not invertible!")
        return None

    inv = [
        [(k[1][1]*inv_det) % 26, (-k[0][1]*inv_det) % 26],
        [(-k[1][0]*inv_det) % 26, (k[0][0]*inv_det) % 26]
    ]

    return inv


# 🔓 Decryption
def dec(ct, key):
    k, r = get_key_matrix(key)

    if r != 2:
        print("Decryption implemented only for 2x2 key")
        return ""

    inv_k = inverse_key_matrix(k)
    if not inv_k:
        return ""

    pt = ""

    for idx in range(0, len(ct), r):
        block = [ord(ct[idx+i]) - 65 for i in range(r)]
        res = [0]*r

        for i in range(r):
            for j in range(r):
                res[i] += inv_k[i][j] * block[j]

        for i in range(r):
            pt += chr((res[i] % 26) + 65)

    return pt


# 🎯 Menu Driven (your format)
def hill_cipher():
    key = input("Enter key (perfect square length, e.g., 4 letters): ")
    ct = ""

    while True:
        c = int(input("\n1. Encrypt\n2. Decrypt\n3. Exit\nEnter choice: "))

        match c:
            case 1:
                msg = input("Enter message: ")
                ct = enc(msg, key)
                print("Encrypted:", ct)

            case 2:
                if ct == "":
                    ct = input("Enter ciphertext: ")
                pt = dec(ct, key)
                print("Decrypted:", pt)

            case 3:
                break

            case _:
                print("Invalid choice")


# Run
hill_cipher()