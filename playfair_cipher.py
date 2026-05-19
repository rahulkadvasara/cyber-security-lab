# PC
def create_matrix(key):
    key = key.upper().replace("J", "I")
    seen = set()
    mat = []

    # Add key letters
    for ch in key:
        if ch not in seen:
            seen.add(ch)
            mat.append(ch)

    # Add remaining letters
    for ch in "ABCDEFGHIKLMNOPQRSTUVWXYZ":
        if ch not in seen:
            mat.append(ch)

    return [mat[i*5:(i+1)*5] for i in range(5)]


def find_pos(mat, ch):
    for i in range(5):
        for j in range(5):
            if mat[i][j] == ch:
                return i, j


def prepare_text(pt):
    pt = pt.upper().replace("J", "I")
    res = ""
    i = 0

    while i < len(pt):
        a = pt[i]
        b = pt[i+1] if i+1 < len(pt) else 'X'

        if a == b:
            res += a + 'X'
            i += 1
        else:
            res += a + b
            i += 2

    if len(res) % 2 != 0:
        res += 'X'

    return res


# 🔐 Encryption
def enc(pt, key):
    mat = create_matrix(key)
    pt = prepare_text(pt)
    ct = ""

    for i in range(0, len(pt), 2):
        a, b = pt[i], pt[i+1]
        r1, c1 = find_pos(mat, a)
        r2, c2 = find_pos(mat, b)

        if r1 == r2:  # same row
            ct += mat[r1][(c1+1) % 5] + mat[r2][(c2+1) % 5]
        elif c1 == c2:  # same column
            ct += mat[(r1+1) % 5][c1] + mat[(r2+1) % 5][c2]
        else:  # rectangle
            ct += mat[r1][c2] + mat[r2][c1]

    return ct


# 🔓 Decryption
def dec(ct, key):
    mat = create_matrix(key)
    pt = ""

    for i in range(0, len(ct), 2):
        a, b = ct[i], ct[i+1]
        r1, c1 = find_pos(mat, a)
        r2, c2 = find_pos(mat, b)

        if r1 == r2:  # same row
            pt += mat[r1][(c1-1) % 5] + mat[r2][(c2-1) % 5]
        elif c1 == c2:  # same column
            pt += mat[(r1-1) % 5][c1] + mat[(r2-1) % 5][c2]
        else:  # rectangle
            pt += mat[r1][c2] + mat[r2][c1]

    return pt


# 🎯 Main Menu (like your Caesar style)
def playfair_cipher():
    key = input("Enter key: ")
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
playfair_cipher()