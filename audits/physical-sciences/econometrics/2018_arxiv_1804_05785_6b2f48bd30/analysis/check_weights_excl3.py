import numpy as np
fig={
 (4,-4):-0.238,(3,-3):0.004,(4,-3):-0.004,
 (2,-2):0.395,(3,-2):0.304,(4,-2):0.304,
 (1,-1):-0.158,(2,-1):-0.293,(3,-1):-0.283,(4,-1):-0.096,
 (1,0):-0.004,(2,0):-0.042,(3,0):0.016,(4,0):0.034,
 (1,1):0.024,(2,1):0.020,(3,1):-0.041,
 (1,2):0.063,(2,2):-0.065,
 (1,3):0.075,
}
def compute(n,G,T=5):
    n=np.array(n);N=int(n.sum()); earr=[];tarr=[]
    for e,c in enumerate(n,start=1):
        for _ in range(c):
            for t in range(T): earr.append(e);tarr.append(t)
    earr=np.array(earr);tarr=np.array(tarr);rel=tarr-earr
    def dd(x):
        X=x.reshape(N,T,-1) if x.ndim==2 else x.reshape(N,T)
        if X.ndim==3: return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean(axis=(0,1),keepdims=True)).reshape(-1,X.shape[2])
        return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean()).reshape(-1)
    X=np.zeros((len(earr),len(G)))
    for j,g in enumerate(G): X[:,j]=(rel==g)
    Xd=dd(X);W={}
    for e in [1,2,3,4]:
        for l in range(-4,6):
            if not np.any((earr==e)&(rel==l)): continue
            y=((earr==e)&(rel==l)).astype(float);beta,*_=np.linalg.lstsq(Xd,dd(y),rcond=None);W[(e,l)]=beta[G.index(-2)]
    return W

for label,G in [("stated G incl3",[-3,-2,0,1,2,3]),("excl3 G",[-3,-2,0,1,2]),("excl3 and -3? ",[-2,0,1,2])]:
    W=compute([252,176,163,65],G)
    print("\n",label,G)
    errs=[]
    for k in sorted(fig,key=lambda k:(k[1],k[0])):
        errs.append(abs(W.get(k,0)-fig[k])); print(k,f"calc{W.get(k,0):+.3f} fig{fig[k]:+.3f} diff{W.get(k,0)-fig[k]:+.3f}")
    print("MAE",np.mean(errs))
    for l in range(-4,4):
        if any((e,l) in W for e in [1,2,3,4]): print(f" sum l={l} {sum(W.get((e,l),0) for e in [1,2,3,4] if (e,l) in W):+.3f}")
