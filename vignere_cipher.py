# VC
def enc(pt, key):
    pt = pt.replace(' ', '')
    ct = ''

    for i in range(len(pt)):
        k = ord(key[i % len(key)]) - 65

        if pt[i].islower():
            ct += chr(((ord(pt[i]) - 97 + k) % 26) + 97)
        else:
            ct += chr(((ord(pt[i]) - 65 + k) % 26) + 65)

    return ct


def dc(ct, key):
    pt = ''

    for i in range(len(ct)):
        k = ord(key[i % len(key)]) - 65

        if ct[i].islower():
            pt += chr(((ord(ct[i]) - 97 - k) % 26) + 97)
        else:
            pt += chr(((ord(ct[i]) - 65 - k) % 26) + 65)

    return pt


def vignere_cipher():
    key = input("Enter key: ").upper()
    ct = ""

    while True:
        c = int(input("\n1. Encrypt\n2. Decrypt\n3. Exit\nEnter choice: "))

        match c:
            case 1:
                pt = input("Enter message: ")
                ct = enc(pt, key)
                print("Encrypted:", ct)

            case 2:
                if ct == "":
                    ct = input("Enter ciphertext: ")
                pt = dc(ct, key)
                print("Decrypted:", pt)

            case 3:
                break

            case _:
                print("Invalid choice")


# Run
vignere_cipher()