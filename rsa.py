# rsa
def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


# 🔑 Modular inverse (d such that e*d ≡ 1 mod phi)
def mod_inv(e, phi):
    for i in range(1, phi):
        if (e * i) % phi == 1:
            return i
    return -1


# ⚡ Fast modular exponentiation
def helper(m, e, n):
    return pow(m, e, n)


def rsa():
    p = int(input("Enter first prime no.: "))
    q = int(input("Enter second prime no.: "))

    n = p * q
    phi = (p - 1) * (q - 1)

    e = int(input("Enter e (1 < e < phi and gcd(e,phi)=1): "))

    # Validate e
    if gcd(e, phi) != 1:
        print("Invalid e! Not coprime with phi.")
        return

    d = mod_inv(e, phi)
    if d == -1:
        print("Modular inverse not found!")
        return

    print("Public Key (e, n):", (e, n))
    print("Private Key (d, n):", (d, n))

    c = 0

    while True:
        ch = int(input("\n1. Encrypt\n2. Decrypt\n3. Exit\nEnter choice: "))

        match ch:
            case 1:
                m = int(input("Enter message (integer): "))
                c = helper(m, e, n)
                print("Encrypted:", c)

            case 2:
                if c == 0:
                    c = int(input("Enter ciphertext: "))
                m = helper(c, d, n)
                print("Decrypted:", m)

            case 3:
                break

            case _:
                print("Invalid choice")


# Run
rsa()