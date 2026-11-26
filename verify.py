"""Exact residual for all row orbits with an outstanding vertical witness."""
from itertools import product
R=[(h,l,d) for h in range(4) for l in range(h+1) for d in ([0] if l==h else [0,1])]
T=[[0]*len(R) for t in R]
for i,(u,v,need) in enumerate(R):
    for a,b in product(range(4),repeat=2):
        if need and a<u:
            continue
        flag=int((a>b and a>u) or (b>a and b>v))
        j=R.index((max(a,b),min(a,b),flag))
        T[i][j]+=1
Q=[1,-10,1,-236,-270,-945,-532,-576]
B=[(1 if h==l else 2) if d==int(h>l) else 0 for h,l,d in R]
C=[int(not d) for h,l,d in R]

TARGET=[0,4,44,244,600,1086,944,576]
V=[C]
for _ in range(len(Q)-1):
    V.append([sum(x*y for x,y in zip(row,V[-1])) for row in T])
res=[sum(Q[j]*V[-1-j][i] for j in range(len(Q))) for i in range(len(R))]
assert not any(res),res
a=[0]+[sum(x*y for x,y in zip(B,v)) for v in V]
p=[sum(Q[j]*a[i-j] for j in range(min(i,len(Q)-1)+1)) for i in range(len(a))]
assert p==TARGET+[0],p
if __name__=='__main__':
    print('States',len(R),'; all vector residuals zero; numerator:',p[:-1])
