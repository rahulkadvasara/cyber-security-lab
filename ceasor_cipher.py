def enc(pt,key):
    ct='' 
    for i in pt:
        if i.islower():
            ct+=chr((ord(i)+key-97)%26+97)
        elif i.isupper():
            ct+=chr((ord(i)+key-65)%26+65)
        else:
            ct+=i  
    return ct

def dc(ct,key):
    pt=''
    for i in ct:
        if i.islower():
            pt+=chr((ord(i)-key-97)%26+97)
        elif i.isupper():
            pt+=chr((ord(i)-key-65)%26+65)
        else:
            pt+=i
    return pt

def ceasor_cipher():
    msg=input("Enter message:")
    key=int(input("Enter key:"))
    while True:
        c=int(input("ENter your choice\n1. Encrypt\n2. Decrypt\n3. Exit\n"))
        match c:
            case 1:
                ct=enc(msg,key)
                print("Encrypted: ",ct)
            case 2:
                pt=dc(ct,key)
                print("Decrypted: ",pt)
            case 3:
                break

ceasor_cipher()