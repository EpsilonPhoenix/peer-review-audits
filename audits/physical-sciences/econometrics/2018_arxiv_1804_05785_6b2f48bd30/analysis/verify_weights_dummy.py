import numpy as np
n=[252,176,163,65]
uid=[];tarr=[];earr=[]
u=0
for ei,c in enumerate(n,start=1):
    for _ in range(c):
        for t in range(5): uid.append(u);tarr.append(t);earr.append(ei)
        u+=1
uid=np.array(uid);tarr=np.array(tarr);earr=np.array(earr);rel=tarr-earr;N=len(uid)
G=[-3,-2,0,1,2,3]
X=np.zeros((N,len(G)))
for j,g in enumerate(G): X[:,j]=(rel==g)
# explicit dummies: unit (656, drop last?), time (5 drop last), bins 6 ; use lstsq (rank deficient dropped cols handled)
U=np.zeros((N,656)); U[np.arange(N),uid]=1
Tm=np.zeros((N,4))
for t in range(4): Tm[:,t]=(tarr==t)
D=np.hstack([U,Tm,X])
print("design",D.shape,"rank",np.linalg.matrix_rank(D))
for (e,l) in [(4,-4),(1,3),(2,-2),(3,0),(2,1),(4,-1),(4,0)]:
    y=((earr==e)&(rel==l)).astype(float)
    beta,*_=np.linalg.lstsq(D,y,rcond=None)
    print((e,l),"coef mu-2 bin (dummy OLS)=",beta[-6+1])
