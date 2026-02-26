def enc(pt, r):
    pt = pt.replace(' ', '')
    n = len(pt)
    rails = ['' for _ in range(r)]
    
    rail = 0
    d = 1
    for char in pt:
        rails[rail] += char
        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1
        rail += d
    
    ct = ''.join(rails)
    return ct


def dec(ct, r):
    n = len(ct)
    
    rc = [0] * r
    rail = 0
    d = 1
    for i in range(n):
        rc[rail] += 1
        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1
        rail += d
    
    rails = []
    idx = 0
    for i in range(r):
        rails.append(list(ct[idx:idx + rc[i]]))
        idx += rc[i]
    
    pt = ''
    rail = 0
    d = 1
    ri = [0] * r
    for i in range(n):
        pt += rails[rail][ri[rail]]
        ri[rail] += 1
        if rail == 0:
            d = 1
        elif rail == r - 1:
            d = -1
        rail += d
    
    return pt


def rail_fence_cipher():
    pt=input("Enter message:")
    r=int(input("Enter rail count:"))
    while True:
        c=int(input("Enter your choice\n1. Encrypt\n2. Decrypt\n3. Exit\n"))
        match c:
            case 1:
                ct=enc(pt,r)
                print("Encrypted: ",ct)
            case 2:
                pt=dec(ct,r)
                print("Decrypted: ",pt)
            case 3:
                break

rail_fence_cipher()