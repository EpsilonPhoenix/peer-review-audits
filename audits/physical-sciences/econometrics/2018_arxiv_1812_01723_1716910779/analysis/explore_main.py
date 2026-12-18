import numpy as np, math, time, sys
MU=np.array([math.exp(0.125),10.0,0.21888,402.0])
SD=np.array([math.sqrt(math.exp(0.5)-math.exp(0.25)),0.5416447506051295,0.04453406785821403,56.639209034185])
def freg(W): return 210+27.4*W[:,0]+13.7*(W[:,1]+W[:,2]+W[:,3])
def fps(W): return 0.75*(-W[:,0]+0.5*W[:,1]-0.25*W[:,2]-0.1*W[:,3])
def logistic(a): return 1/(1+np.exp(-np.clip(a,-35,35)))
def fit_logit(X,D):
    g=np.zeros(X.shape[1])
    for it in range(50):
        p=logistic(X@g); W=p*(1-p)
        grad=X.T@(D-p); H=(X*W[:,None]).T@X
        try: step=np.linalg.solve(H,grad)
        except np.linalg.LinAlgError: step=np.linalg.lstsq(H,grad,rcond=None)[0]
        g+=step
        if np.max(np.abs(step))<1e-10: break
    return g
def fit_ipt(X,D):
    g=fit_logit(X,D)
    for it in range(50):
        e=np.exp(np.clip(X@g,-35,35))
        grad=X.T@(D-(1-D)*e); H=(X*((1-D)*e)[:,None]).T@X
        try: step=np.linalg.solve(H,grad)
        except np.linalg.LinAlgError: step=np.linalg.lstsq(H,grad,rcond=None)[0]
        g+=step
        if np.max(np.abs(step))<1e-10: break
    return g

def run(dgp,R=1000,n=1000,seed=1):
    rng=np.random.default_rng(seed)
    names=["TWFEraw","OR","IPW_HT","IPW_std","DR","DRimp"]
    vals={k:np.empty(R) for k in names}
    for r in range(R):
        X=rng.standard_normal((n,4))
        T=np.column_stack([np.exp(0.5*X[:,0]),10+X[:,1]/(1+np.exp(X[:,0])),(0.6+X[:,0]*X[:,2]/25)**3,(20+X[:,1]+X[:,3])**2])
        Z=(T-MU)/SD
        Wreg=Z if dgp in (1,2) else X
        Wps=Z if dgp in (1,3) else X
        p_true=logistic(fps(Wps))
        D=(rng.random(n)<p_true).astype(float)
        f=freg(Wreg)
        v=D*f+rng.standard_normal(n)
        Y0=f+v+rng.standard_normal(n)
        Y1=2*f+v+rng.standard_normal(n)
        dY=Y1-Y0
        Xobs=np.column_stack([np.ones(n),Z]); pibar=D.mean()
        vals["TWFEraw"][r]=dY[D==1].mean()-dY[D==0].mean()
        X0=Xobs[D==0]; y0=dY[D==0]
        beta_or,*_=np.linalg.lstsq(X0,y0,rcond=None); mu0=Xobs@beta_or
        vals["OR"][r]=np.mean(D*(dY-mu0))/pibar
        gamma=fit_logit(Xobs,D); pihat=logistic(Xobs@gamma)
        vals["IPW_HT"][r]=np.mean(((D-pihat)/(1-pihat))*dY)/pibar
        w1=D/pibar; w0raw=(1-D)*pihat/(1-pihat); w0=w0raw/np.mean(w0raw)
        vals["IPW_std"][r]=np.mean((w1-w0)*dY)
        vals["DR"][r]=np.mean((w1-w0)*(dY-mu0))
        gi=fit_ipt(Xobs,D); pii=logistic(Xobs@gi)
        wts0=pii[D==0]/(1-pii[D==0])
        beta_w,*_=np.linalg.lstsq(X0*np.sqrt(wts0)[:,None],y0*np.sqrt(wts0),rcond=None); mu0w=Xobs@beta_w
        w0rawi=(1-D)*pii/(1-pii); w0i=w0rawi/np.mean(w0rawi)
        vals["DRimp"][r]=np.mean((w1-w0i)*(dY-mu0w))
    print(f"\n=== DGP{dgp} R={R} seed={seed} ===")
    paper={
    1: {"TWFEraw":(-20.952,21.123,6392.2),"OR":(-0.001,0.100,10.2),"IPW_HT":(0.026,2.774,8078.0),"IPW_std":(0.008,1.132,1286.4),"DR":(-0.001,0.106,11.1),"DRimp":(-0.001,0.106,10.9)},
    2: {"TWFEraw":(-19.286,19.468,6640.3),"OR":(-0.001,0.100,10.1),"IPW_HT":(2.010,3.298,7048.3),"IPW_std":(-0.794,1.225,891.7),"DR":(-0.001,0.104,10.7),"DRimp":(-0.001,0.104,10.6)},
    3: {"TWFEraw":(-13.170,13.364,12687.9),"OR":(-1.384,1.868,1514.4),"IPW_HT":(0.011,3.198,10062.5),"IPW_std":(-0.030,1.427,1988.0),"DR":(-0.051,1.214,1400.9),"DRimp":(-0.071,1.015,971.2)},
    4: {"TWFEraw":(-16.385,16.538,13160.7),"OR":(-5.204,5.364,1666.6),"IPW_HT":(-1.085,2.656,6151.4),"IPW_std":(-3.954,4.215,2156.5),"DR":(-3.188,3.454,1704.9),"DRimp":(-2.529,2.720,970.1)},
    }[dgp]
    for k in names:
        v=vals[k]; bias=v.mean(); rmse=np.sqrt(np.mean(v**2)); empN=v.var(ddof=1)*n
        pb,pr,pa=paper[k]
        print(f"{k:9s} bias={bias:9.3f} (paper {pb:9.3f}) RMSE={rmse:8.3f} (paper {pr:8.3f}) empVarN={empN:9.1f} paperAsyV={pa}")

if __name__=="__main__":
    dgps=[int(a) for a in sys.argv[1].split(",")]
    R=int(sys.argv[2]) if len(sys.argv)>2 else 1000
    for d in dgps:
        t=time.time(); run(d,R=R,seed=100+d); print("time",round(time.time()-t,1))
