def enc(pt,key):
    n=len(key)
    r=int(n**0.5)
    idx=0
    k=[[-1 for j in range(r)] for i in range(r)]

    for i in range(r):
        for j in range(r):
            if key[idx].islower():
                k[i][j]=ord(key[idx])-97
            else:
                k[i][j]=ord(key[idx])-65
            idx+=1
    l=len(pt)
    while l%r!=0:
        pt+='Z'
        l+=1
    ct=''
    idx=0

    while idx<l:
        tmp=[[0] for i in range(r)]
        for i in range(r):
            if pt[idx+i].islower():
                tmp[i][0]=ord(pt[idx+i])-97
            else:
                tmp[i][0]=ord(pt[idx+i])-65
        m=0
        res=[[0] for i in range(r)]
        for i in range(r):
            for j in range(r):
                res[i][0]+=k[i][j]*tmp[j][0]
        for i in range(r):
            val = res[i][0] % 26
            if pt[idx + i].isupper():
                ct += chr(val + 65)
            else:
                ct += chr(val + 97)
        idx+=r

    
    return ct

def dc(ct,key):
    pass



print(enc("Attack","CDDG"))

# Need to add lower and uppercase condition