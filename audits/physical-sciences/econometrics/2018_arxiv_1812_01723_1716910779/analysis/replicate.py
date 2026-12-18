import numpy as np, math, time, sys
rng_global=np.random.default_rng(20261217)
# population standardization constants
MU=np.array([math.exp(0.125),10.0,0.21888,402.0])
SD=np.array([math.sqrt(math.exp(0.5)-math.exp(0.25)),0.5416447506051295,0.04453406785821403,56.639209034185])
def freg(W): return 210+27.4*W[:,0]+13.7*(W[:,1]+W[:,2]+W[:,3])
def fps(W): return 0.75*(-W[:,0]+0.5*W[:,1]-0.25*W[:,2]-0.1*W[:,3])
def logistic(a): return 1/(1+np.exp(-np.clip(a,-35,35)))
def fit_logit(X,D,gamma0=None,iters=30):
    g=np.zeros(X.shape[1]) if gamma0 is None else gamma0.copy()
    for it in range(iters):
        p=logistic(X@g)
        W=p*(1-p)
        grad=X.T@(D-p)
        H=(X*W[:,None]).T@X
        try: step=np.linalg.solve(H+1e-10*np.eye(len(g)),grad)
        except np.linalg.LinAlgError: step=np.linalg.lstsq(H,grad,rcond=None)[0]
        g+=step
        if np.max(np.abs(step))<1e-9: break
    return g
def fit_ipt(X,D,iters=50):
    # gamma0 from logit fit as start maybe; objective concave?
    g=np.zeros(X.shape[1])
    # start at logit gamma
    g=fit_logit(X,D,g,iters=20)
    for it in range(iters):
        e=np.exp(np.clip(X@g,-35,35))
        # moment: X'(D-(1-D)e)=0 ; Jacobian derivative wrt g: -X' diag((1-D)e) X
        grad=X.T@(D-(1-D)*e)
        H=(X*((1-D)*e)[:,None]).T@X
        try: step=np.linalg.solve(H+1e-10*np.eye(len(g)),grad)
        except: step=np.linalg.lstsq(H,grad,rcond=None)[0]
        g+=step
        if np.max(np.abs(step))<1e-10: break
    return g

def run(dgp,R=2000,n=1000,seed=1):
    rng=np.random.default_rng(seed)
    est_names=["TWFE_raw","TWFE_poolZ","TWFE_poolNoZ","OR","IPW_HT","IPW_std","DR","DRimp"]
    vals={k:np.empty(R) for k in est_names}
    # store variance estimates for TWFE candidates
    var_poolZ_naive=np.empty(R); var_poolZ_clust=np.empty(R); var_poolNoZ_naive=np.empty(R); var_raw_robust=np.empty(R)
    bound_hats=[]; bound_trueplug=[]
    # true params for starting values: logit gamma true if PS in Z: intercept0, coef fps coefs; if PS in X, pseudo approx 0 start
    for r in range(R):
        X=rng.standard_normal((n,4))
        x1,x2,x3,x4=X[:,0],X[:,1],X[:,2],X[:,3]
        T=np.column_stack([np.exp(0.5*x1),10+x2/(1+np.exp(x1)),(0.6+x1*x3/25)**3,(20+x2+x4)**2])
        Z=(T-MU)/SD
        if dgp==1: Wreg,Wps=Z,Z
        elif dgp==2: Wreg,Wps=Z,X
        elif dgp==3: Wreg,Wps=X,Z
        else: Wreg,Wps=X,X
        p_true=logistic(fps(Wps))
        D=(rng.random(n)<p_true).astype(float)
        f=freg(Wreg)
        v=rng.standard_normal(n)+D*f
        eps0=rng.standard_normal(n); eps1_0=rng.standard_normal(n); eps1_1=rng.standard_normal(n)
        Y0=f+v+eps0
        Y1=2*f+v+np.where(D==1,eps1_1,eps1_0)
        dY=Y1-Y0
        Xobs=np.column_stack([np.ones(n),Z])
        pibar=D.mean()
        # TWFE raw
        vals["TWFE_raw"][r]=dY[D==1].mean()-dY[D==0].mean()
        # raw robust var (for delta regression on D with intercept, heterosked robust approx): var of diff means
        var_raw_robust[r]= dY[D==1].var(ddof=1)/max((D==1).sum(),1)+dY[D==0].var(ddof=1)/max((D==0).sum(),1)
        # pooled levels
        Ystack=np.concatenate([Y0,Y1]); Post=np.concatenate([np.zeros(n),np.ones(n)]); Dstack=np.concatenate([D,D]); Zstack=np.vstack([Z,Z])
        XpoolZ=np.column_stack([np.ones(2*n),Post,Dstack,Dstack*Post,Zstack])
        beta_poolZ, *_ = np.linalg.lstsq(XpoolZ,Ystack,rcond=None)
        vals["TWFE_poolZ"][r]=beta_poolZ[3]
        # naive homosk var * n (AsyV scale: Var(beta)*n ? they report AsyV such that var approx AsyV/n ; n here units)
        resid=Ystack-XpoolZ@beta_poolZ
        XtX_inv=np.linalg.inv(XpoolZ.T@XpoolZ)
        sigma2=resid@resid/(2*n-XpoolZ.shape[1])
        var_poolZ_naive[r]=sigma2*XtX_inv[3,3]*n  # AsyV scale
        # cluster robust by unit (pairs): meat sum over units of (X_i' resid_i)(...)' ; resid pairs
        score=XpoolZ*resid[:,None]
        # group sum pairs: first n period0, next n period1 aligned same unit order
        ssum=score[:n]+score[n:]
        meat=ssum.T@ssum
        Vclust=XtX_inv@meat@XtX_inv
        var_poolZ_clust[r]=Vclust[3,3]*n
        XpoolNo=np.column_stack([np.ones(2*n),Post,Dstack,Dstack*Post])
        beta_poolNo,*_=np.linalg.lstsq(XpoolNo,Ystack,rcond=None)
        vals["TWFE_poolNoZ"][r]=beta_poolNo[3]
        resid2=Ystack-XpoolNo@beta_poolNo
        XtX2_inv=np.linalg.inv(XpoolNo.T@XpoolNo)
        var_poolNoZ_naive[r]=(resid2@resid2/(2*n-4))*XtX2_inv[3,3]*n
        # OR
        X0=Xobs[D==0]; y0=dY[D==0]
        beta_or,*_=np.linalg.lstsq(X0,y0,rcond=None)
        mu0=Xobs@beta_or
        vals["OR"][r]=np.mean(D*(dY-mu0))/pibar
        # logit MLE
        gamma=fit_logit(Xobs,D)
        pihat=logistic(Xobs@gamma)
        odds=pihat*np.clip(1-pihat,1e-12,None)**-1
        # HT
        vals["IPW_HT"][r]=np.mean(((D-pihat)/(1-pihat))*dY)/pibar
        # weights
        w1=D/pibar
        w0raw=(1-D)*pihat/(1-pihat); w0=w0raw/np.mean(w0raw)
        vals["IPW_std"][r]=np.mean((w1-w0)*dY)
        vals["DR"][r]=np.mean((w1-w0)*(dY-mu0))
        # improved
        gamma_ipt=fit_ipt(Xobs,D)
        pi_ipt=logistic(Xobs@gamma_ipt)
        wts0=pi_ipt[D==0]/(1-pi_ipt[D==0])
        # WLS among controls: solve (X' W X) b = X'W y
        Xw=X0*np.sqrt(wts0)[:,None]; yw=y0*np.sqrt(wts0)
        beta_wls,*_=np.linalg.lstsq(Xw,yw,rcond=None)
        mu0w=Xobs@beta_wls
        w0raw_i=(1-D)*pi_ipt/(1-pi_ipt); w0i=w0raw_i/np.mean(w0raw_i)
        vals["DRimp"][r]=np.mean((w1-w0i)*(dY-mu0w))
        # bound plug-in per rep using pihat MLE and OLS m1,m0 for delta by group
        X1g=Xobs[D==1]; beta1,*_=np.linalg.lstsq(X1g,dY[D==1],rcond=None)
        m1hat=Xobs@beta1; m0hat=mu0
        tau_dr=vals["DR"][r]
        bhat=np.mean(D*((m1hat-m0hat-tau_dr)**2+(dY-m1hat)**2)+(1-D)*(pihat/(1-pihat))**2*(dY-m0hat)**2)/pibar**2
        bound_hats.append(bhat)
    print(f"=== DGP{dgp} R={R} ===")
    for k in est_names:
        v=vals[k]; bias=v.mean(); rmse=np.sqrt(np.mean(v**2)); sd=v.std(ddof=1)
        print(f"{k:14s} bias={bias:9.4f} medbias={np.median(v):9.4f} RMSE={rmse:8.4f} sd={sd:7.4f} var*n={sd**2*n:9.1f}")
    print(f"TWFE_poolZ naive AsyV avg={var_poolZ_naive.mean():.1f} cluster AsyV avg={var_poolZ_clust.mean():.1f} poolNoZ naive={var_poolNoZ_naive.mean():.1f} rawRobustAsyV={np.mean(var_raw_robust)*n:.1f}")
    print(f"Bound plug-in (MLE pi, OLS m) avg={np.mean(bound_hats):.3f} sd={np.std(bound_hats):.3f}")
    return vals

if __name__=="__main__":
    dgps=[int(a) for a in sys.argv[1].split(",")] if len(sys.argv)>1 else [1]
    R=int(sys.argv[2]) if len(sys.argv)>2 else 2000
    for d in dgps:
        t=time.time(); run(d,R=R,seed=100+d); print("time",time.time()-t)
