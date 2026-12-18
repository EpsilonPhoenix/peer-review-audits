import numpy as np, math, time
var2=0.5416447506051295**2
MU=np.array([math.exp(0.125),10.0,0.21888,402.0])
m6=0.6**6+15*0.6**4*(1/625)+15*0.6**2*(9/390625)+(225/244140625)
var3=m6-0.21888**2
SD=np.array([math.sqrt(math.exp(0.5)-math.exp(0.25)), math.sqrt(var2), math.sqrt(var3), math.sqrt(3208)])
print("MU",MU,"SD",SD,"var2",var2,"var3",var3)

def freg(W): return 210+27.4*W[:,0]+13.7*(W[:,1]+W[:,2]+W[:,3])
def fps(W): return 0.75*(-W[:,0]+0.5*W[:,1]-0.25*W[:,2]-0.1*W[:,3])
def logistic(a): return 1/(1+np.exp(-a))

def run(dgp,R=400,n=1000,seed=7):
    rng=np.random.default_rng(seed)
    taus=np.empty(R)
    cand={k:np.empty(R) for k in ["poolZ_naive","poolZ_cluster","poolNoZ_naive","poolNoZ_cluster","delta_robust","delta_naive"]}
    for r in range(R):
        X=rng.standard_normal((n,4))
        T=np.column_stack([np.exp(0.5*X[:,0]),10+X[:,1]/(1+np.exp(X[:,0])),(0.6+X[:,0]*X[:,2]/25)**3,(20+X[:,1]+X[:,3])**2])
        Z=(T-MU)/SD
        Wreg=Z if dgp in (1,2) else X
        Wps=Z if dgp in (1,3) else X
        p=logistic(fps(Wps))
        D=(rng.random(n)<p).astype(float)
        f=freg(Wreg)
        v=D*f+rng.standard_normal(n)
        Y0=f+v+rng.standard_normal(n)
        Y1=2*f+v+rng.standard_normal(n)
        dY=Y1-Y0
        taus[r]=dY[D==1].mean()-dY[D==0].mean()
        cand["delta_robust"][r]=(dY[D==1].var(ddof=1)/np.sum(D==1)+dY[D==0].var(ddof=1)/np.sum(D==0))*n
        Xd=np.column_stack([np.ones(n),D])
        bd,*_=np.linalg.lstsq(Xd,dY,rcond=None)
        rd=dY-Xd@bd
        cand["delta_naive"][r]=(rd@rd/(n-2))*np.linalg.inv(Xd.T@Xd)[1,1]*n
        Ys=np.concatenate([Y0,Y1]); Post=np.concatenate([np.zeros(n),np.ones(n)]); Ds=np.concatenate([D,D]); Zs=np.vstack([Z,Z])
        for name,Xp in [("poolZ",np.column_stack([np.ones(2*n),Post,Ds,Ds*Post,Zs])),("poolNoZ",np.column_stack([np.ones(2*n),Post,Ds,Ds*Post]))]:
            b,*_=np.linalg.lstsq(Xp,Ys,rcond=None)
            resid=Ys-Xp@b
            XtXi=np.linalg.inv(Xp.T@Xp)
            cand[name+"_naive"][r]=(resid@resid/(2*n-Xp.shape[1]))*XtXi[3,3]*n
            score=Xp*resid[:,None]
            ssum=score[:n]+score[n:]
            meat=ssum.T@ssum
            V=XtXi@meat@XtXi
            cand[name+"_cluster"][r]=V[3,3]*n
    empN=taus.var(ddof=1)*n
    print(f"\nDGP{dgp} R={R} TWFE bias={taus.mean():.3f} empVarN={empN:.1f} sd={taus.std(ddof=1):.4f}")
    for k,v in cand.items():
        print(f"  {k:16s} avgAsyV={v.mean():10.1f} ratio_to_emp={v.mean()/empN:.3f} median={np.median(v):.1f}")
    print("  reported Table1 AsyV:", {1:6392.2,2:6640.3,3:12687.9,4:13160.7}[dgp], "empVarN_from_table=", {1:7194.8,3:5147.6}[dgp])

t=time.time()
for d in [1,3]:
    run(d,R=400,seed=100+d)
print("elapsed",time.time()-t)
