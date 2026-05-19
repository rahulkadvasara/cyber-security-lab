# CC
def enc(pt, key):
    ct = ''
    for ch in pt:
        if ch.islower():
            ct += chr((ord(ch) - 97 + key) % 26 + 97)
        elif ch.isupper():
            ct += chr((ord(ch) - 65 + key) % 26 + 65)
        else:
            ct += ch
    return ct


def dc(ct, key):
    pt = ''
    for ch in ct:
        if ch.islower():
            pt += chr((ord(ch) - 97 - key) % 26 + 97)
        elif ch.isupper():
            pt += chr((ord(ch) - 65 - key) % 26 + 65)
        else:
            pt += ch
    return pt


def ceasor_cipher():
    key = int(input("Enter key: "))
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
                pt = dc(ct, key)
                print("Decrypted:", pt)

            case 3:
                break

            case _:
                print("Invalid choice")


# Run
ceasor_cipher()