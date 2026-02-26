def enc(pt,key):
    pt=pt.replace(' ','')
    n=len(pt)
    m=len(key)
    ct=''
        
    for i in range(n):
        if pt[i].islower():
            ct+=chr(((((ord(pt[i])-97)+(ord(key[i%m])-65)))%26)+97)
        else:
            ct+=chr(((((ord(pt[i])-65)+(ord(key[i%m])-65)))%26)+65)
    return ct

def dc(ct,key):
    n=len(ct)
    m=len(key)
    pt=''
    
    for i in range(n):
        if ct[i].islower():
            pt+=chr((((ord(ct[i])-97)-(ord(key[i%m])-65))%26)+97)
        else:
            pt+=chr(((ord(ct[i])-ord(key[i%m]))%26)+65)
    return pt


def vignere_cipher():
    pt=input("Enter message:")
    key=input("Enter key:")
    key=key.upper()
    while True:
        c=int(input("Enter your choice\n1. Encrypt\n2. Decrypt\n3. Exit\n"))
        match c:
            case 1:
                ct=enc(pt,key)
                print("Encrypted: ",ct)
            case 2:
                pt=dc(ct,key)
                print("Decrypted: ",pt)
            case 3:
                break

vignere_cipher()