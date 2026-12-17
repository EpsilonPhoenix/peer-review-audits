import itertools, numpy as np

def static_weights(cohorts, T):
    # cohorts: list of E for each unit, np.inf for never (use T+999)
    n=len(cohorts)
    Y=[]; D=[]; idx=[]
    for i,E in enumerate(cohorts):
        for t in range(1,T+1):
            idx.append((i,t))
            D.append(1.0 if t>=E else 0.0)
    D=np.array(D)
    # design: unit FE (n), period FE (T-1, drop first), D
    cols=[]
    # unit dummies all
    for i in range(n):
        cols.append(np.array([1.0 if ii==i else 0.0 for ii,tt in idx]))
    for t in range(2,T+1):
        cols.append(np.array([1.0 if tt==t else 0.0 for ii,tt in idx]))
    Z=np.column_stack(cols)  # FE design
    # residualize D on Z
    coef, *_ = np.linalg.lstsq(Z,D,rcond=None)
    Dres = D - Z@coef
    denom = Dres@D  # = Dres@Dres if projection
    # tau_static = sum Dres*Y / denom ; weight on tau_it for treated obs = Dres_it/denom (since Y mean includes Dres*tau*D /denom)
    w = Dres/denom
    weights_treated=[w[k] for k,(i,t) in enumerate(idx) if D[k]==1]
    return min(weights_treated) if weights_treated else None, w, idx, D

def prop4_quantities(cohorts,T):
    finite=[E for E in cohorts if E<=T]
    if not finite: return None
    efirst=min(finite)
    if efirst<=1: return None
    never=[E for E in cohorts if E>T]
    N1star=len(never)*(efirst-1)
    N0star=sum(max(0, min(E,T+1)-efirst) for E in finite)  # untreated since efirst: t=efirst..E-1 count E-efirst
    # Wait formula: for ever-treated, periods >=efirst and <E : count = E-efirst if E>efirst else 0
    N0star=sum(max(0,E-efirst) for E in finite)
    return N1star,N0star

counter=0; total=0; examples=[]
# enumerate cohort multisets small: units up to 5, T up to 5, E in 2..T or inf(=T+1 sentinel)
for T in range(3,6):
    choices=list(range(2,T+1))+[10**6]
    for n in range(2,6):
        for cohorts in itertools.combinations_with_replacement(choices,n):
            if all(E> T for E in cohorts): continue
            if min(cohorts)>T: continue
            if min(cohorts)<=1: continue
            q=prop4_quantities(list(cohorts),T)
            if q is None: continue
            N1s,N0s=q
            mw,_,_,_=static_weights(list(cohorts),T)
            cond_pred = (N1s>=N0s)
            cond_actual = (mw>=-1e-9)
            total+=1
            if cond_pred!=cond_actual:
                counter+=1
                if len(examples)<20:
                    examples.append((T,cohorts,N1s,N0s,mw))
print(f"Prop4 enumeration total={total} mismatches={counter}")
for e in examples: print(e)

# Prop3 specific
mw,w,idx,D=static_weights([2,3],3)
print("\nProp3 weights treated:")
for k,(i,t) in enumerate(idx):
    if D[k]==1: print(i,t,w[k])
print("min",mw)

# Prop1 shift check symbolic numeric: two cohorts, random outcomes fit fully dynamic?
# Instead check design rank deficiency: full dynamic design columns unit FE, period FE, horizon dummies (h!=-1)
def full_dyn_rank(cohorts,T):
    idx=[(i,t) for i,E in enumerate(cohorts) for t in range(1,T+1)]
    cols=[]
    names=[]
    n=len(cohorts)
    for i in range(n):
        cols.append([1.0 if ii==i else 0 for ii,tt in idx]); names.append(f"a{i}")
    for t in range(2,T+1):
        cols.append([1.0 if tt==t else 0 for ii,tt in idx]); names.append(f"b{t}")
    horizons=sorted(set(t-cohorts[i] for i,t in idx if t-cohorts[i]!=-1))
    for h in horizons:
        cols.append([1.0 if (tt-cohorts[ii]==h) else 0 for ii,tt in idx]); names.append(f"tau{h}")
    Z=np.array(cols).T
    return Z.shape, np.linalg.matrix_rank(Z), horizons

print("\nFull dynamic rank (no never):")
for cohorts,T in [([2,3],3),([2,4],5),([3,5],6)]:
    print(cohorts,T,full_dyn_rank(cohorts,T))
print("With never-treated (E=100):")
for cohorts,T in [([2,3,100],3),([2,4,100],5)]:
    print(cohorts,T,full_dyn_rank(cohorts,T))

# Theorem2 equivalence: full OLS with saturated treated dummies vs untreated-only FE fit, on Table1 extended + random
rng=np.random.default_rng(0)
def equiv_test(cohorts,T,seed=1):
    rng=np.random.default_rng(seed)
    n=len(cohorts); idx=[(i,t) for i in range(n) for t in range(1,T+1)]
    D=np.array([1.0 if tt>=cohorts[ii] else 0 for ii,tt in idx])
    treated=[k for k in range(len(idx)) if D[k]==1]; untreated=[k for k in range(len(idx)) if D[k]==0]
    # true params
    alpha=rng.normal(size=n); beta=np.concatenate([[0],rng.normal(size=T-1)])
    tau={k:rng.normal() for k in treated}
    Y=np.array([alpha[i]+beta[t-1]+(tau.get(k,0)) for k,(i,t) in enumerate(idx)])+rng.normal(scale=0.3,size=len(idx))
    # FE design (unit all, period drop first)
    def fe_design(idxs):
        rows=[]
        for k in idxs:
            i,t=idx[k]; row=np.zeros(n+T-1); row[i]=1
            if t>1: row[n+t-2]=1
            rows.append(row)
        return np.array(rows)
    Zfe=fe_design(list(range(len(idx))))
    # full: FE + treated dummies each treated obs
    Zfull=[Zfe]
    Td=np.zeros((len(idx),len(treated)))
    for j,k in enumerate(treated): Td[k,j]=1
    Zfull=np.column_stack([Zfe,Td])
    coef_full,*_=np.linalg.lstsq(Zfull,Y,rcond=None)
    tau_full=coef_full[n+T-1:]
    # untreated only
    coef_u,*_=np.linalg.lstsq(Zfe[untreated],Y[untreated],rcond=None)
    tau_imp=Y[treated]-Zfe[treated]@coef_u
    return np.max(np.abs(tau_full-tau_imp)), tau_full, tau_imp

print("\nTheorem2 equivalence maxdiff (random):")
for cohorts,T in [([2,3],3),([2,4,100],5),([2,3,4],5)]:
    print(cohorts, equiv_test(cohorts,T)[0])
