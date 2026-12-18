import numpy as np
rng=np.random.default_rng(5)
def ols(X,y):
    b,*_=np.linalg.lstsq(X,y,rcond=None); return b
def md(a,b): return float(np.max(np.abs(np.array(a,float)-np.array(b,float))))
# Common timing: treated cohort starts q=4, T=6, never-treated present. Unbalanced: random missing (s_it)
N=150; T=6; q=4
d=(rng.random(N)<0.5).astype(float)
y=rng.normal(size=(N,T)); ci=rng.normal(size=N)
for i in range(N):
    for t in range(1,T+1):
        v=ci[i]+0.3*t
        if d[i] and t>=q: v+=1+0.2*(t-q)
        y[i,t-1]=v+rng.normal(scale=.5)
s=(rng.random((N,T))>0.25)  # observed
s[:,0]=True  # ensure at least?
obs=[(i,t) for i in range(N) for t in range(T) if s[i,t]]
Ti=s.sum(axis=1).astype(float)
# f_ri = Ti^{-1} sum_t s_it f_rt = Ti^{-1} s_ir  (complete-case mean over observed periods)
def fri(r,i): return (1.0/Ti[i])*(1.0 if s[i,r-1] else 0.0)
# FE version on complete cases: y on di*f_st (s>=q), f_st, unit FE
Xfe=[]; 
for i,t in obs:
    tt=t+1
    r=[d[i]*(1 if tt==ss else 0) for ss in range(q,T+1)]+[1 if tt==ss else 0 for ss in range(2,T+1)]+list(np.eye(N)[i])
    Xfe.append(r)
bfe=ols(np.array(Xfe), np.array([y[i,t] for i,t in obs]))
# POLS (10.6): y on 1, di*f_qt..di*f_Tt, f2t..fTt, di*f_qi..di*f_Ti, f2i..fTi
Xpo=[]
for i,t in obs:
    tt=t+1
    r=[1.0]+[d[i]*(1 if tt==ss else 0) for ss in range(q,T+1)]+[1 if tt==ss else 0 for ss in range(2,T+1)]
    r+=[d[i]*fri(ss,i) for ss in range(q,T+1)]+[fri(ss,i) for ss in range(2,T+1)]
    Xpo.append(r)
bpo=ols(np.array(Xpo), np.array([y[i,t] for i,t in obs]))
print("Unbalanced common-timing FE tau", bfe[:3])
print("POLS (10.6) tau", bpo[1:4])
print("maxdiff tau", md(bfe[:3], bpo[1:4]))
# Also check with alternative interpretation f_ri = (1/T) sum? paper def garbled; Ti^{-1} is Wooldridge2019 complete-case
