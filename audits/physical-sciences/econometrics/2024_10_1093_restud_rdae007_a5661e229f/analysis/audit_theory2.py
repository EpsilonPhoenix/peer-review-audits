import itertools, numpy as np

# --- Prop4 restricted to genuine staggered variation (>=2 distinct finite cohorts, D not collinear with FE) ---
def static_weights(cohorts,T):
    n=len(cohorts); idx=[(i,t) for i in range(n) for t in range(1,T+1)]
    D=np.array([1.0 if t>=cohorts[i] else 0.0 for i,t in idx])
    cols=[]
    for i in range(n): cols.append(np.array([1.0 if ii==i else 0 for ii,tt in idx]))
    for t in range(2,T+1): cols.append(np.array([1.0 if tt==t else 0 for ii,tt in idx]))
    Z=np.column_stack(cols)
    # check D collinear with FE: residual norm (D must be estimable)
    coef,*_=np.linalg.lstsq(Z,D,rcond=None); Dres=D-Z@coef
    denom=float(Dres@Dres)
    if denom<1e-10: return None, denom
    w=Dres/denom
    wt=[w[k] for k in range(len(idx)) if D[k]==1]
    return (min(wt) if wt else None), denom

def nstars(cohorts,T):
    finite=[E for E in cohorts if E<=T]; efirst=min(finite)
    N1=len([E for E in cohorts if E>T])*(efirst-1)
    N0=sum(max(0,E-efirst) for E in finite)
    return N1,N0

mism=0; total=0; ex=[]
for T in range(3,7):
    choices=list(range(2,T+1))+[10**6]
    for n in range(2,7):
        for cohorts in itertools.combinations_with_replacement(choices,n):
            finite=[E for E in cohorts if E<=T]
            if len(set(finite))<2: continue  # genuine staggered: >=2 distinct event dates
            mw,den=static_weights(list(cohorts),T)
            if mw is None: continue
            N1,N0=nstars(list(cohorts),T); total+=1
            if (N1>=N0)!=(mw>=-1e-9):
                mism+=1
                if len(ex)<10: ex.append((T,cohorts,N1,N0,mw))
print(f"Prop4 genuine-staggered: total={total} mismatches={mism} {ex}")

# degenerate single cohort
for cohorts,T in [((2,2),3),((2,2,2),4)]:
    print("single-cohort",cohorts,T,"nstars",nstars(list(cohorts),T), "static denom/minw", static_weights(list(cohorts),T))

# --- Prop1 proper coding: never-treated have no horizon dummies ---
def rank_design(cohorts,T,never=False):
    n=len(cohorts); idx=[(i,t) for i in range(n) for t in range(1,T+1)]
    cols=[]
    for i in range(n): cols.append([1.0 if ii==i else 0 for ii,tt in idx])
    for t in range(2,T+1): cols.append([1.0 if tt==t else 0 for ii,tt in idx])
    horizons=sorted(set(t-cohorts[i] for i,t in idx if cohorts[i]<=T and t-cohorts[i]!=-1))
    for h in horizons:
        cols.append([1.0 if (cohorts[ii]<=T and tt-cohorts[ii]==h) else 0 for ii,tt in idx])
    Z=np.array(cols).T
    return Z.shape[1]-np.linalg.matrix_rank(Z), horizons
print("Prop1 deficiency (cols-rank): no-never [2,3]/3", rank_design([2,3],3))
print("Prop1 deficiency: no-never [2,4]/5", rank_design([2,4],5))
print("Prop1 deficiency: with never [2,3,inf]/3", rank_design([2,3,10**6],3))
print("Prop1 deficiency: with never [2,4,inf]/5", rank_design([2,4,10**6],5))

# --- Prop6 counterexample: extended Table1, A treated t=2, B t=3, add t=4 ---
# Units A,B periods1..4. Untreated obs: A1,B1,B2. Target tau_A4-tau_B4.
# Aggregate estimator (YA4-YB4)-(YA1-YB1) unbiased. Individual E[Y_A4(0)]=aA+b4 from untreated?
# Design for untreated expectations in params [aA,aB,b1,b2,b3,b4] (no normalization; b3 also free but no untreated at 3/4)
rows = {
 'A1':[1,0,1,0,0,0],
 'B1':[0,1,1,0,0,0],
 'B2':[0,1,0,1,0,0],
}
targets={'A4(0)':[1,0,0,0,0,1],'B4(0)':[0,1,0,0,0,1],'diff A4-B4 (0) part':[1,-1,0,0,0,0]}
U=np.array(list(rows.values()),float)
for name,tgt in targets.items():
    tgt=np.array(tgt,float)
    # exists c: c @ U = tgt  <=> tgt in row space of U
    # solve U.T c = tgt, check residual via lstsq
    c,res,rank,sv=np.linalg.lstsq(U.T,tgt,rcond=None)
    resid=np.max(np.abs(U.T@c-tgt))
    print(f"Prop6 target {name}: rowspace_resid={resid:.2e}  {'EXISTS' if resid<1e-9 else 'NO unbiased linear estimator from untreated'}  c={np.round(c,3)}")
# Verify aggregate estimator unbiased for tau diff: coefficients on all obs in terms [aA,aB,b1..b4,tau...]
# Estimator: YA4 - YB4 - YA1 + YB1. Treated A4,B4 also A2,B3 not in estimator.
print("Aggregate est expectation check: (aA+b4+tA4)-(aB+b4+tB4)-(aA+b1)+(aB+b1) = tA4-tB4  (b4,a cancel)")

# --- Theorem2 aggregate invariance for identified estimands when individual tau not identified (Table1, T=3, diff tauA3-tauB3 and tauA2) ---
rng=np.random.default_rng(2)
cohorts=[2,3]; T=3; n=2
idx=[(i,t) for i in range(n) for t in range(1,T+1)]
D=np.array([1.0 if t>=cohorts[i] else 0 for i,t in idx]); treated=[k for k in range(6) if D[k]==1]; untreated=[k for k in range(6) if D[k]==0]
alpha=np.array([1.0,4.0]); beta=np.array([7.0,9.0,20.0])  # beta1 not normalized to test invariance
tau_true={(0,2):3.0,(0,3):11.0,(1,3):5.0}
Y=np.array([alpha[i]+beta[t-1]+tau_true.get((i,t),0) for i,t in idx])
def fe(idxs):
    R=[]
    for k in idxs:
        i,t=idx[k]; r=np.zeros(n+T-1); r[i]=1
        if t>1: r[n+t-2]=1
        R.append(r)
    return np.array(R)
Zfe=fe(range(6))
coef_u,*_=np.linalg.lstsq(Zfe[untreated],Y[untreated],rcond=None)
tau_imp_untr = Y[treated]-Zfe[treated]@coef_u
# full saturated
Td=np.zeros((6,len(treated)))
for j,k in enumerate(treated): Td[k,j]=1
coef_f,*_=np.linalg.lstsq(np.column_stack([Zfe,Td]),Y,rcond=None)
tau_full=coef_f[n+T-1:]
print("Table1 treated obs idx", [idx[k] for k in treated])
print("imputation tau (min-norm untreated FE):", np.round(tau_imp_untr,4))
print("full OLS tau (min-norm):", np.round(tau_full,4))
print("true tau A2,A3,B3:", [tau_true[idx[k]] for k in treated])
print("diff A3-B3: imp", tau_imp_untr[1]-tau_imp_untr[2], "full", tau_full[1]-tau_full[2], "true", tau_true[(0,3)]-tau_true[(1,3)])
print("A2: imp", tau_imp_untr[0], "full", tau_full[0], "true", tau_true[(0,2)])
