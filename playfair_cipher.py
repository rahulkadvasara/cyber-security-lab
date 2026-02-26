def creat_mat(key):
    mat=[['' for j in range(5)] for i in range(5)]
    alpha=[i for i in range(26)]
    alpha[9]=-1
    i,j=0,0
    for ch in key:
        idx=ord(ch)-65
        if j>4:
            j=0
            i+=1
        if alpha[idx]!=-1:
            mat[i][j]=ch
            j+=1
            alpha[idx]=-1
    for k in range(26):
        if alpha[k]!=-1:
            if j>4:
                j=0
                i+=1
            mat[i][j]=chr(k+65)
            j+=1
    return mat

def enc(pt,key):
    mat=creat_mat(key)
    pt=pt.replace("J","I")
    prs=[]
    i,j=0,0
    while j<len(pt):
        continue