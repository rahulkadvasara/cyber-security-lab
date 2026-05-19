# DH
def dh():
    p = int(input("Enter prime number p: "))
    g = int(input("Enter primitive root g: "))

    x = int(input("Enter private key of User 1: "))
    y = int(input("Enter private key of User 2: "))

    # 🔑 Public keys
    r1 = pow(g, x, p)
    r2 = pow(g, y, p)

    # 🔐 Shared secret keys
    k1 = pow(r2, x, p)
    k2 = pow(r1, y, p)

    print("\n--- Public Keys ---")
    print("User 1 Public Key:", r1)
    print("User 2 Public Key:", r2)

    print("\n--- Shared Secret Keys ---")
    print("User 1 Key:", k1)
    print("User 2 Key:", k2)

    # ✅ Verification
    if k1 == k2:
        print("\nKey Exchange Successful!")
    else:
        print("\nError in Key Exchange!")


# Run
dh()