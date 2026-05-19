# DS
# 🔑 Modular inverse
def mod_inv(a, m):
    for i in range(1, m):
        if (a * i) % m == 1:
            return i
    return -1


def dsa():
    # Small values for simplicity (exam/demo)
    p = int(input("Enter prime p: "))
    q = int(input("Enter prime q (factor of p-1): "))
    g = int(input("Enter g: "))

    # Private key
    x = int(input("Enter private key x (<q): "))
    y = pow(g, x, p)   # Public key

    print("\nPublic key (y):", y)

    # 🔐 Signature generation
    k = int(input("Enter random k (<q): "))
    m = int(input("Enter message (integer): "))

    r = pow(g, k, p) % q
    k_inv = mod_inv(k, q)
    s = (k_inv * (m + x * r)) % q

    print("\nSignature (r, s):", (r, s))

    # 🔍 Verification
    w = mod_inv(s, q)
    u1 = (m * w) % q
    u2 = (r * w) % q

    v = ((pow(g, u1, p) * pow(y, u2, p)) % p) % q

    print("\nVerification value v:", v)

    if v == r:
        print("Signature Verified ✅")
    else:
        print("Signature Invalid ❌")


# Run
dsa()