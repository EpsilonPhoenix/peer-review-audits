import numpy as np
from scipy.optimize import minimize

# figure extracted weights (approx)
fig={
 (4,-4):-0.238,(3,-3):0.004,(4,-3):-0.004,
 (2,-2):0.395,(3,-2):0.304,(4,-2):0.304,
 (1,-1):-0.158,(2,-1):-0.293,(3,-1):-0.283,(4,-1):-0.096,
 (1,0):-0.004,(2,0):-0.042,(3,0):0.016,(4,0):0.034,
 (1,1):0.024,(2,1):0.020,(3,1):-0.041,
 (1,2):0.063,(2,2):-0.065,
 (1,3):0.075,
}

def weights_from_shares(p):
    # p: shares for e=1..4 and inf (optional), population OLS via constructing large counts proportional (round to ints with scale 10000)
    scale=20000
    counts=np.round(np.array(p)*scale).astype(int)
    # build expanded arrays cohort-major
    earr=[];tarr=[]
    cohorts=[1,2,3,4,999]
    for e,c in zip(cohorts,counts):
        for _ in range(c):
            for t in range(5): earr.append(e);tarr.append(t)
    earr=np.array(earr);tarr=np.array(tarr); rel=tarr-earr
    N=counts.sum(); G=[-3,-2,0,1,2,3]
    def dd(x):
        X=x.reshape(N,5,-1) if x.ndim==2 else x.reshape(N,5)
        if X.ndim==3:
            return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean(axis=(0,1),keepdims=True)).reshape(-1,X.shape[2])
        return (X-X.mean(axis=1,keepdims=True)-X.mean(axis=0,keepdims=True)+X.mean()).reshape(-1)
    X=np.zeros((len(earr),len(G)))
    for j,g in enumerate(G): X[:,j]=(rel==g)
    Xd=dd(X); W={}
    for e in [1,2,3,4]:
        for l in range(-4,4):
            if not np.any((earr==e)&(rel==l)): continue
            y=((earr==e)&(rel==l)).astype(float); yd=dd(y)
            beta,*_=np.linalg.lstsq(Xd,yd,rcond=None); W[(e,l)]=beta[1]
    return W

def loss(p):
    # p shares treated+inf via softmax-ish: use raw proportions passed already normalized
    W=weights_from_shares(p)
    return sum((W[k]-v)**2 for k,v in fig.items())

# grid over never share, treated proportions fixed as Table1
base=np.array([252,176,163,65],float); base/=base.sum()
for pinf in [0,0.2,0.4,0.5,0.6,0.7,0.8]:
    p=np.append(base*(1-pinf),pinf)
    W=weights_from_shares(p)
    err=np.sqrt(np.mean([(W[k]-v)**2 for k,v in fig.items()]))
    print(f"\npinf={pinf} rmse={err:.4f}")
    for l in range(-4,4):
        print(f" l={l:+d} "+" ".join(f"e{e}:{W.get((e,l),0):+.3f}(fig{fig.get((e,l),0):+.3f})" for e in [1,2,3,4] if (e,l) in fig or (e,l) in W))
