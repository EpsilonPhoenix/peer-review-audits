import numpy as np, itertools
# Cohort sizes derived from Table1 Panel D: N656,404,228,65 at waves7-10
N_by_wave=[656,404,228,65]
n1=656-404; n2=404-228; n4=65; n3=228-65
n=np.array([n1,n2,n3,n4]); print("cohort sizes e=1..4",n, "sum",n.sum())

# Table1 checks
print("\nRace counts implied")
for name,p in [("Hisp",0.122),("Black",0.151),("White",0.742),("Other",0.107),("Medicaid",0.05),("Private",0.715),("Medicare",0.072),("Male",0.456)]:
    print(name, p*656, "binary sd sqrt(p(1-p)) sample approx", np.sqrt(p*(1-p)*656/655))
print("Black+White+Other counts 99+487+70=",99+487+70)
print("race all4 sum shares",0.122+0.151+0.742+0.107)
print("insurance sum",0.05+0.715+0.072)

# IW weighted averages excl control cohort4, renormalized over identified deltas (appendix h^l)
# OOP deltas from Table2 panel A, Earn panel B from raw latex table
oop={-3:{3:591},-2:{2:299,3:411},0:{1:2826,2:3031,3:3092},1:{1:825,2:107},2:{1:800}}
earn={-3:{3:-8228},-2:{2:-7691,3:-7964},0:{1:455,2:3032,3:-7107},1:{1:-1670,2:-10826},2:{1:-10670}}
fe_oop={-3:149,-2:203,-1:0,0:3013,1:888,2:1172,3:1914}
iw_oop={-3:591,-2:353,-1:0,0:2960,1:530,2:800}
fe_e={-3:-2642,-2:-5089,-1:0,0:-1225,1:-7508,2:-11102,3:-8780}
iw_e={-3:-8228,-2:-7823,-1:0,0:-863,1:-5435,2:-10670}
def wavg(d):
    tot=sum(n[e-1] for e in d); return sum(n[e-1]*v for e,v in d.items())/tot, tot
for name,dd,tab in [("OOP",oop,iw_oop),("EARN",earn,iw_e)]:
    print("\n",name)
    for l in sorted(dd):
        v,tot=wavg(dd[l]); print(f" l={l} wavg_excl4={v:.2f} tableIW={tab[l]} diff={v-tab[l]:.2f} denomN={tot} hull=[{min(dd[l].values())},{max(dd[l].values())}] FE={ (fe_oop if name=='OOP' else fe_e)[l]}")
    # literal main-text formula incl cohort4 with delta4=0 for l=-2,0 and incl? for others cohort4 undefined
for l in [-2,0]:
    d=dict(oop[l]); d[4]=0; print("OOP literal incl4 l",l, wavg(d))
    d=dict(earn[l]); d[4]=0; print("EARN literal incl4 l",l, wavg(d))

# t stats
print("\n t-stats OOP FE/IW")
se_fe_o={-3:792,-2:480,0:511,1:664,2:983,3:1426}; se_iw_o={-3:1273,-2:698,0:543,1:587,2:1010}
for l in fe_oop: 
    if l in se_fe_o: print(l, round(fe_oop[l]/se_fe_o[l],2), round(iw_oop[l]/se_iw_o[l],2) if l in se_iw_o else None)
print("t EARN")
se_fe_e={-3:3504,-2:3005,0:2742,1:4312,2:5976,3:8332}; se_iw_e={-3:6592,-2:4197,0:2967,1:4348,2:6154}
for l in fe_e: 
    if l in se_fe_e: print(l, round(fe_e[l]/se_fe_e[l],2), round(iw_e[l]/se_iw_e[l],2) if l in se_iw_e else None)

# Differences FE-IW post
print("\nFE-IW diffs OOP post", {l:fe_oop[l]-iw_oop[l] for l in [0,1,2]})
print("FE-IW diffs EARN post", {l:fe_e[l]-iw_e[l] for l in [0,1,2]})
print("FE-IW pre OOP", {l:fe_oop[l]-iw_oop[l] for l in [-3,-2]}, "EARN", {l:fe_e[l]-iw_e[l] for l in [-3,-2]})

# Compute FE weights omega_{e,l}^{-2} via auxiliary regression on constructed balanced panel
# units: cohort e=1..4 counts n, t=0..4, regressors D^l for l in G=[-3,-2,0,1,2,3] plus unit & time FE.
# Equivalent population/sample OLS with dummies; construct expanded design with unit FE via demeaning? n=656 units *5 =3280 rows, unit dummies 656 feasible with sparse lstsq / demeaning two-way within transformation for balanced panel: double-demean all vars (unit mean, time mean, grand) then OLS.
rows=[]
# Build arrays: for each cohort repeated
unit_id=[]; tarr=[]; earr=[]
for ei,cnt in enumerate(n, start=1):
    for u in range(cnt):
        for t in range(5):
            unit_id.append((ei,u)); tarr.append(t); earr.append(ei)
unit_id=np.array([hash(x) for x in unit_id]); # not stable grouping? hash tuple ok within run but use factorize instead
# redo factorize
uid=[]; 
k=0
for ei,cnt in enumerate(n, start=1):
    for u in range(cnt):
        for t in range(5): uid.append(k)
        k+=1
uid=np.array(uid); tarr=np.array(tarr); earr=np.array(earr)
G=[-3,-2,0,1,2,3]
def double_demean(x):
    # x (R,) or (R,m), balanced 656x5 order unit-major
    X=x.reshape(656,5,-1) if x.ndim==2 else x.reshape(656,5)
    if X.ndim==3:
        grand=X.mean(axis=(0,1),keepdims=True); umean=X.mean(axis=1,keepdims=True); tmean=X.mean(axis=0,keepdims=True)
        return (X-umean-tmean+grand).reshape(-1,X.shape[2])
    else:
        grand=X.mean(); umean=X.mean(axis=1,keepdims=True); tmean=X.mean(axis=0,keepdims=True)
        return (X-umean-tmean+grand).reshape(-1)
X=np.zeros((len(uid),len(G)))
rel=tarr-earr
for j,g in enumerate(G): X[:,j]=(rel==g)
Xd=double_demean(X)
print("\nWeights omega^{-2}: rows e,l -> coef on D^{-2} (index1) in aux reg of 1{E=e}D^l")
weights={}
for e in [1,2,3,4]:
    for l in range(-4,4):
        if not np.any((earr==e)&(rel==l)): continue
        y=((earr==e)&(rel==l)).astype(float)
        yd=double_demean(y)
        beta, *_ = np.linalg.lstsq(Xd, yd, rcond=None)
        w=beta[G.index(-2)]; weights[(e,l)]=w
        print(f" e={e} l={l:+d} w={w:+.4f}")
print("\nSums by l over feasible e:")
for l in range(-4,4):
    s=sum(weights.get((e,l),0) for e in [1,2,3,4] if (e,l) in weights)
    print(l, round(s,6), "n_cohorts_feasible", sum(1 for e in [1,2,3,4] if (e,l) in weights))
# Check prediction of FE mu-2 from IW deltas? Need CATT_{e,l} for all e,l incl e4 and l3 etc not in Table2 (IW deltas only e1-3, t<=3). FE includes t4,l=-4 etc. Cannot reconstruct fully.
# Year of admission check if assigned interview years 2006,2008,2010,2012
years=np.array([2006,2008,2010,2012]); m=(n*years).sum()/n.sum(); sd=np.sqrt((n*(years-m)**2).sum()/(n.sum()-1))
print("\nYear if cohort interview year 06/08/10/12 mean sd(sample)",m,sd)
years2=np.array([2005,2007,2009,2011]); m2=(n*years2).sum()/n.sum(); sd2=np.sqrt((n*(years2-m2)**2).sum()/(n.sum()-1))
print("Year if 05/07/09/11",m2,sd2)
