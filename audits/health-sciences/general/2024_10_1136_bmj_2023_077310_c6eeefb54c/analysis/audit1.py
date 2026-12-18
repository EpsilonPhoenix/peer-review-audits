import math
from math import log, sqrt, erf

def p_from(est, lo, hi):
    se = (math.log(hi)-math.log(lo))/(2*1.96)
    z = math.log(est)/se if se else float('inf')
    # two-sided normal p
    p = math.erfc(abs(z)/math.sqrt(2))
    return se,z,p

# name, est, lo, hi, class, grade
data=[
 ("all-cause mort dose",1.02,1.01,1.03,"III","moderate"),
 ("all-cause mort non",1.21,1.15,1.27,"II","low"),
 ("CVD mort dose",1.05,1.02,1.08,"IV","low"),
 ("CVD mort non",1.50,1.37,1.63,"I","very low"),
 ("cancer mort",1.00,0.81,1.24,"V","low"),
 ("heart mort dose",1.18,0.95,1.47,"V","low"),
 ("heart mort non",1.66,1.51,1.84,"II","low"),
 ("cancer overall",1.12,1.06,1.19,"III","very low"),
 ("colorectal dose",1.04,1.01,1.07,"IV","low"),
 ("colorectal non",1.23,1.10,1.38,"III","very low"),
 ("breast dose",1.03,0.98,1.09,"V","low"),
 ("breast non",1.15,0.99,1.34,"V","very low"),
 ("CNS tumours",1.20,0.87,1.65,"V","very low"),
 ("CLL",1.08,0.80,1.45,"V","very low"),
 ("pancreatic",1.24,0.85,1.79,"V","very low"),
 ("prostate dose",0.99,0.97,1.02,"V","moderate"),
 ("prostate non",1.02,0.93,1.12,"V","low"),
 ("adverse sleep",1.41,1.24,1.61,"II","low"),
 ("anxiety",1.48,1.37,1.59,"I","low"),
 ("combined mental",1.53,1.43,1.63,"I","low"),
 ("depressive",1.22,1.16,1.28,"II","low"),
 ("asthma",1.20,0.99,1.46,"V","very low"),
 ("wheezing",1.40,1.27,1.55,"II","low"),
 ("CVD events dose",1.04,1.02,1.06,"III","low"),
 ("CVD events non",1.35,1.18,1.54,"III","very low"),
 ("CVD morbidity dose",1.04,1.02,1.06,"III","low"),
 ("CVD morbidity non",1.20,1.09,1.33,"III","low"),
 ("hypertension",1.23,1.11,1.37,"III","very low"),
 ("hypertriglyceridaemia",0.95,0.60,1.50,"V","very low"),
 ("low HDL",2.02,1.27,3.21,"IV","very low"),
 ("Crohn",1.71,1.37,2.14,"IV","low"),
 ("ulcerative colitis",1.17,0.86,1.61,"V","very low"),
 ("abdominal obesity dose",1.05,1.02,1.07,"III","low"),
 ("abdominal obesity non",1.41,1.18,1.68,"III","very low"),
 ("hyperglycaemia",1.10,0.34,3.52,"V","very low"),
 ("metabolic syndrome",1.25,1.09,1.42,"IV","very low"),
 ("NAFLD",1.23,1.03,1.46,"IV","very low"),
 ("overweight+obesity dose",1.03,1.01,1.06,"IV","moderate"),
 ("overweight+obesity non",1.29,1.05,1.58,"IV","low"),
 ("overweight dose",1.06,1.03,1.10,"III","low"),
 ("overweight non",1.36,1.14,1.63,"III","very low"),
 ("obesity dose",1.07,1.03,1.11,"III","low"),
 ("obesity non",1.55,1.36,1.77,"II","low"),
 ("T2D dose",1.12,1.11,1.13,"I","moderate"),
 ("T2D non",1.40,1.23,1.59,"II","very low"),
]
print(f"n={len(data)}")
from collections import Counter
print("class", Counter(d[4] for d in data))
print("grade", Counter(d[5] for d in data))
sig=[]; nonsig=[]; gt1=[]; lt1=[]; eq1=[]
p_lt_1e6=[]
for name,est,lo,hi,cls,gr in data:
    se,z,p=p_from(est,lo,hi)
    inc = lo<=1<=hi
    if inc: nonsig.append(name)
    else: sig.append(name)
    if est>1: gt1.append(name)
    elif est<1: lt1.append(name)
    else: eq1.append(name)
    if p<1e-6: p_lt_1e6.append((name,cls,p,z))
    # check geometric centre consistency: est should approx sqrt(lo*hi) within rounding
    gm=math.sqrt(lo*hi)
    if abs(math.log(est/gm))>0.02:
        print(f" centre mismatch {name} est={est} gm={gm:.4f} logratio={math.log(est/gm):.4f}")
print(f"sig (CI excl 1)={len(sig)} nonsig={len(nonsig)}")
print("nonsig:", nonsig)
print(f">1:{len(gt1)} <1:{lt1} =1:{eq1}")
print("CI includes null among >1:", sum(1 for n,est,lo,hi,_,_ in data if est>1 and lo<=1<=hi), " /42 =", sum(1 for n,est,lo,hi,_,_ in data if est>1 and lo<=1<=hi)/42)
print("\np<1e-6 by CI:")
for x in p_lt_1e6: print(x)
print("count p<1e-6", len(p_lt_1e6))
# percentages
for num,den,label in [(32,45,"32/45"),(11,32,"11/32"),(13,45,"13/45"),(8,45,"8/45"),(7,28,"7/28"),(9,28,"9/28"),(5,28,"5/28"),(28,45,"28/45"),(13+8,45,"hetero mod+high 21/45"),(22,45,"GRADE low 22/45"),(19,45,"very low"),(4,45,"moderate"),(42,45,"gt1"),(39,45,"87% tools 39/45"),(4,45,"classI"),(7,45,"classII"),(13,45,"classIII"),(8,45,"classIV"),(13,45,"classV")]:
    print(label, num/den*100)
# p sorted
print("\nall p sorted:")
rows=[]
for name,est,lo,hi,cls,gr in data:
    se,z,p=p_from(est,lo,hi); rows.append((p,name,cls))
for p,name,cls in sorted(rows): print(f"{p:.3e} class{cls} {name}")
# check class V vs nonsig mismatch, class I/II vs p<1e-6
print("\nClass checks:")
for name,est,lo,hi,cls,gr in data:
    se,z,p=p_from(est,lo,hi)
    if cls=="V" and p<0.05: print(" V but sig",name,p)
    if cls!="V" and p>=0.05: print(" non-V but nonsig",name,p)
    if cls in ("I","II") and p>=1e-6: print(" I/II but p>=1e-6 (rounded CI)",name,p)
    if cls=="III" and p<1e-6: print(" III but p<1e-6",name,p)
