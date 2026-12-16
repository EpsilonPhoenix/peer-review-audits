import numpy as np
from scipy.optimize import fsolve, brentq

table2_correct = {
2:(-16.1555357,0.3419595),
3:(-0.1752271,0.5177952),
4:(0.7189524,0.6118408),
5:(0.7968514,0.6640983),
6:(0.8439391,0.7162407),
7:(0.8711581,0.7537107),
8:(0.8777521,0.7772273),
9:(0.9069923,0.7962306),
10:(0.9196087,0.8101526),
11:(0.9226216,0.8230926),
12:(0.9379797,0.8362582),
13:(0.9439415,0.8447007),
14:(0.9475888,0.8518829),
15:(0.9551004,0.8613108),
16:(0.9600758,0.8679611),
17:(0.9622725,0.8740207),
18:(0.9607997,0.8784127),
19:(0.9659541,0.8837482),
20:(0.9635534,0.8870441),
}

def metrics(eps):
    # eps list for i=1..
    N=len(eps)
    y=np.array([i+eps[i-1] for i in range(1,N+1)],float)
    p=np.array([float(i) for i in range(1,N+1)],float)
    sst=((y-y.mean())**2).sum()
    sse=((y-p)**2).sum()
    r2=1-sse/sst if sst!=0 else np.nan
    smape=np.mean(np.abs(p-y)/((np.abs(p)+np.abs(y))/2))
    cn=1-smape/2
    return r2,cn

# Solve N=2 for eps1,eps2 using both equations, multiple starts
target_r2,target_cn=table2_correct[2]
sols=[]
for a0 in np.linspace(-1,2,13):
    for b0 in np.linspace(-1,2,13):
        def f(x):
            r,c=metrics(x)
            return [r-target_r2, c-target_cn]
        try:
            sol,info,ier,mesg=fsolve(f,[a0,b0],full_output=True)
        except Exception as e:
            continue
        if ier==1 and np.max(np.abs(f(sol)))<1e-8:
            if not any(np.max(np.abs(sol-s))<1e-6 for s in sols):
                sols.append(sol)
                print("N2 sol",sol, metrics(sol))
print("sols",sols)
if not sols:
    raise SystemExit
eps=list(sols[0])
print("start eps",eps)

# Now incrementally solve eps_N from R2 alone and from cn alone, compare
for N in range(3,21):
    tr,tc=table2_correct[N]
    def find_from(idx):
        # idx 0=r2,1=cn ; scan bracket for sign changes in eps_new in [-0.99*i ..? search -2..3]
        sols=[]
        grid=np.linspace(-3,5,1601)
        vals=[]
        for en in grid:
            r,c=metrics(eps+[en])
            vals.append((r-tr) if idx==0 else (c-tc))
        vals=np.array(vals)
        for k in range(len(grid)-1):
            if vals[k]==0:
                sols.append(grid[k])
            elif vals[k]*vals[k+1]<0:
                try:
                    root=brentq(lambda en: (metrics(eps+[en])[idx]-(tr if idx==0 else tc)), grid[k],grid[k+1])
                    sols.append(root)
                except Exception as e:
                    pass
        return sols
    s_r=find_from(0)
    s_c=find_from(1)
    print(f"N={N} fromR2={ [round(x,7) for x in s_r]} fromCn={[round(x,7) for x in s_c]}")
    # choose solution that matches both if close
    chosen=None
    for x in s_r:
        for yv in s_c:
            if abs(x-yv)<1e-4:
                chosen=x; break
    if chosen is None:
        print("  NO COMMON SOLUTION; stopping")
        break
    eps.append(chosen)
    print("  chosen eps_N",chosen,"metrics",metrics(eps))
print("recovered eps",eps)
# Now test wrong model: polynomial through first 10 real points (deg 9 interpolating? paper says 10-th degree polynomial exactly passing through points ri for 1<=i<=10)
# A degree <=9 polynomial through 10 points is unique; degree 10 (?) would be underdetermined - they say 10-th degree polynomial exactly passing... maybe they mean degree 9? Or 10 points -> 9th degree.
# Let's compute both interpretations if possible.
if len(eps)==20:
    xs=np.arange(1,21,dtype=float)
    ys=xs+np.array(eps)
    # interpolating polynomial deg9 through first 10
    coeff=np.polyfit(xs[:10],ys[:10],9)  # highest first
    pred_w=np.polyval(coeff,xs)
    print("pred_w deg9",pred_w)
    for N in range(2,21):
        y=ys[:N]; p=pred_w[:N]
        r2=1-((y-p)**2).sum()/((y-y.mean())**2).sum()
        smape=np.mean(np.abs(p-y)/((np.abs(p)+np.abs(y))/2))
        cn=1-smape/2
        print(N, r2, cn)
