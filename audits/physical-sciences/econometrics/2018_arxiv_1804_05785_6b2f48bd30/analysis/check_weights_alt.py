import numpy as np

def compute_weights(n):
    n=np.array(n,float); N=int(n.sum())
    uid=[];tarr=[];earr=[]
    k=0
    for ei,cnt in enumerate(n.astype(int),start=1):
        for u in range(cnt):
            for t in range(5): uid.append(k);tarr.append(t);earr.append(ei)
            k+=1
    # if N not integer? assume ints
    uid=np.array(uid);tarr=np.array(tarr);earr=np.array(earr); rel=tarr-earr
    G=[-3,-2,0,1,2,3]
    def dd(x):
        X=x.reshape(N,5,-1) if x.ndim==2 else x.reshape(N,5)
        if X.ndim==3:
            return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean(axis=(0,1),keepdims=True)).reshape(-1,X.shape[2])
        return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean()).reshape(-1)
    X=np.zeros((len(uid),len(G)))
    for j,g in enumerate(G): X[:,j]=(rel==g)
    Xd=dd(X)
    W={}
    for e in [1,2,3,4]:
        for l in range(-4,4):
            if not np.any((earr==e)&(rel==l)): continue
            y=((earr==e)&(rel==l)).astype(float); yd=dd(y)
            beta,*_=np.linalg.lstsq(Xd,yd,rcond=None); W[(e,l)]=beta[1]
    return W

for label,n in [("table1 shares",[252,176,163,65]),("equal",[164,164,164,164]),("dobkin-ish?",[200,180,160,116])]:
    W=compute_weights(n); print("\n",label,n)
    for l in range(-4,4):
        vals=[f"e{e}:{W.get((e,l),0):+.3f}" for e in [1,2,3,4] if (e,l) in W]
        print(f" l={l:+d} "+" ".join(vals)+f" sum={sum(W.get((e,l),0) for e in [1,2,3,4] if (e,l) in W):+.3f}")
