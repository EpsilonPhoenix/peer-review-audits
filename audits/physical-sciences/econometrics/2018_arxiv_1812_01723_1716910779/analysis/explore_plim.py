import numpy as np, math
rng=np.random.default_rng(3)
n=3000000
X=rng.standard_normal((n,4))
T=np.column_stack([np.exp(0.5*X[:,0]),10+X[:,1]/(1+np.exp(X[:,0])),(0.6+X[:,0]*X[:,2]/25)**3,(20+X[:,1]+X[:,3])**2])
MUth=np.array([math.exp(0.125),10,0.21888,402.]); SDth=np.array([math.sqrt(math.exp(.5)-math.exp(.25)),0.5416447506051295,0.04453406785821403,56.639209034185])
Z=(T-MUth)/SDth
def freg(W): return 210+27.4*W[:,0]+13.7*(W[:,1]+W[:,2]+W[:,3])
def fps(W): return 0.75*(-W[:,0]+0.5*W[:,1]-0.25*W[:,2]-0.1*W[:,3])
def logistic(a): return 1/(1+np.exp(-np.clip(a,-35,35)))
def fit_logit_pop(Xm,D,iters=100):
    g=np.zeros(Xm.shape[1])
    for it in range(iters):
        p=logistic(Xm@g); W=p*(1-p)
        grad=Xm.T@(D-p); H=(Xm*W[:,None]).T@Xm
        step=np.linalg.solve(H,grad); g+=step
        if np.max(np.abs(step))<1e-12: break
    return g
paperOR={1:-0.001,2:-0.001,3:-1.384,4:-5.204}
paperTWFE={1:-20.952,2:-19.286,3:-13.170,4:-16.385}
paperHT={1:0.026,2:2.010,3:0.011,4:-1.085}
for dgp in [1,2,3,4]:
    Wreg=Z if dgp in (1,2) else X
    Wps=Z if dgp in (1,3) else X
    p_true=logistic(fps(Wps))
    D=(rng.random(n)<p_true).astype(float)
    delta=freg(Wreg)  # conditional mean of DeltaY given X,Z,D (noise mean 0, v cancels)
    Xobs=np.column_stack([np.ones(n),Z])
    # TWFE raw plim
    twfe=delta[D==1].mean()-delta[D==0].mean()
    # OR control-fit
    bc,*_=np.linalg.lstsq(Xobs[D==0],delta[D==0],rcond=None)
    or_c=np.mean(D*(delta-Xobs@bc))/np.mean(D)
    # OR full-fit
    bf,*_=np.linalg.lstsq(Xobs,delta,rcond=None)
    or_f=np.mean(D*(delta-Xobs@bf))/np.mean(D)
    # OR treated-fit (nonsense variant)
    bt,*_=np.linalg.lstsq(Xobs[D==1],delta[D==1],rcond=None)
    or_t=np.mean(D*(delta-Xobs@bt))/np.mean(D)
    # IPW_HT with population pi* (logit linear Z population MLE fit on this sample)
    g=fit_logit_pop(Xobs,D)
    pi=logistic(Xobs@g)
    ht=np.mean(((D-pi)/(1-pi))*delta)/np.mean(D)
    # IPW_std plim
    w1=D/np.mean(D); w0r=(1-D)*pi/(1-pi); w0=w0r/np.mean(w0r)
    ipws=np.mean((w1-w0)*delta)
    dr=np.mean((w1-w0)*(delta-Xobs@bc))
    print(f"DGP{dgp}: TWFE pop={twfe:.3f} (paper {paperTWFE[dgp]}) | ORcontrol={or_c:.3f} ORfull={or_f:.3f} ORtreated={or_t:.3f} (paper {paperOR[dgp]}) | HT={ht:.3f} (paper {paperHT[dgp]}) IPWstd={ipws:.3f} DR={dr:.3f}")
    print(f"   pi* coef={np.round(g,4)}  pi range [{pi.min():.4f},{pi.max():.4f}] frac pi>0.99:{np.mean(pi>0.99):.5f} >0.999:{np.mean(pi>0.999):.6f}")
