import numpy as np
from scipy.optimize import differential_evolution
fig={
 (4,-4):-0.238,(3,-3):0.004,(4,-3):-0.004,
 (2,-2):0.395,(3,-2):0.304,(4,-2):0.304,
 (1,-1):-0.158,(2,-1):-0.293,(3,-1):-0.283,(4,-1):-0.096,
 (1,0):-0.004,(2,0):-0.042,(3,0):0.016,(4,0):0.034,
 (1,1):0.024,(2,1):0.020,(3,1):-0.041,
 (1,2):0.063,(2,2):-0.065,(1,3):0.075,
}
def compute_from_shares(s,G):
    s=np.array(s,float);s/=s.sum();counts=np.round(s*4000).astype(int);N=int(counts.sum())
    earr=[];tarr=[]
    for e,c in enumerate(counts,start=1):
        for _ in range(c):
            for t in range(5): earr.append(e);tarr.append(t)
    earr=np.array(earr);tarr=np.array(tarr);rel=tarr-earr
    def dd(x):
        X=x.reshape(N,5,-1) if x.ndim==2 else x.reshape(N,5)
        if X.ndim==3: return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean(axis=(0,1),keepdims=True)).reshape(-1,X.shape[2])
        return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean()).reshape(-1)
    X=np.zeros((len(earr),len(G)))
    for j,g in enumerate(G): X[:,j]=(rel==g)
    Xd=dd(X);W={}
    for e in [1,2,3,4]:
        for l in range(-4,4):
            if not np.any((earr==e)&(rel==l)): continue
            y=((earr==e)&(rel==l)).astype(float);beta,*_=np.linalg.lstsq(Xd,dd(y),rcond=None);W[(e,l)]=beta[G.index(-2)]
    return W
for label,G in [("incl3",[-3,-2,0,1,2,3]),("excl3",[-3,-2,0,1,2])]:
    def loss(s,G=G):
        W=compute_from_shares(s,G); return np.sqrt(np.mean([(W[k]-v)**2 for k,v in fig.items()]))
    res=differential_evolution(loss,[(0.02,0.6)]*4,maxiter=50,seed=2,polish=True)
    s=res.x/res.x.sum();print("\n",label,"rmse",res.fun,"shares",s,"counts/656",s*656)
    W=compute_from_shares(s,G)
    for k in sorted(fig,key=lambda k:(k[1],k[0])): print(k,f"calc{W[k]:+.3f} fig{fig[k]:+.3f}")
