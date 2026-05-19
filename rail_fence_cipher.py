# RF
def enc(pt, r):
    pt = pt.replace(' ', '')
    rails = ['' for _ in range(r)]

    rail = 0
    d = 1

    for ch in pt:
        rails[rail] += ch

        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1

        rail += d

    return ''.join(rails)


def dec(ct, r):
    n = len(ct)

    # Step 1: count characters in each rail
    rc = [0] * r
    rail, d = 0, 1

    for _ in range(n):
        rc[rail] += 1

        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1

        rail += d

    # Step 2: fill rails
    rails = []
    idx = 0
    for i in range(r):
        rails.append(list(ct[idx:idx + rc[i]]))
        idx += rc[i]

    # Step 3: reconstruct plaintext
    pt = ''
    rail, d = 0, 1
    ri = [0] * r

    for _ in range(n):
        pt += rails[rail][ri[rail]]
        ri[rail] += 1

        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1

        rail += d

    return pt


def rail_fence_cipher():
    r = int(input("Enter rail count: "))
    ct = ""

    while True:
        c = int(input("\n1. Encrypt\n2. Decrypt\n3. Exit\nEnter choice: "))

        match c:
            case 1:
                pt = input("Enter message: ")
                ct = enc(pt, r)
                print("Encrypted:", ct)

            case 2:
                if ct == "":
                    ct = input("Enter ciphertext: ")
                pt = dec(ct, r)
                print("Decrypted:", pt)

            case 3:
                break

            case _:
                print("Invalid choice")


# Run
rail_fence_cipher()