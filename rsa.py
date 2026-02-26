def sk(a,b):
    for i in range(2,b):
        if (a*i)%b==1:
            return i
    return -1

def helper(m,e,n):
    return (m**e)%n


def rsa():
    p=int(input("Enter first prime no.: "))
    q=int(input("Enter second prime no.: "))
    e=int(input("Enter a coprime 'e' where (1<e<(p-1)*(q-1)): "))
    m=int(input("Enter message (integer): "))
    n=p*q
    phi=(p-1)*(q-1)
    d=sk(e,phi)

    while True:
        ch=int(input("Enter your choice\n1. Encrypt\n2. Decrypt\n3. Exit\n"))
        match ch:
            case 1:
                c=helper(m,e,n)
                print("Encrypted: ",c)
            case 2:
                print("Decrypted: ",helper(c,d,n))
            case 3:
                break

rsa()