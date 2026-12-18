import math

# Table 1 hardcoded from paper
# rows: method -> [Amaz SURF, Amaz D6, Amaz D7, Dslr SURF, Dslr D6, Dslr D7] each (mean, spread or None)
T = {
 "LogReg(S)": [(9.63,1.4),(48.58,1.3),(53.56,1.5),(24.22,1.8),(88.77,1.2),(87.38,2.2)],
 "SVM(S)": [(11.05,2.3),(52.22,1.7),(53.90,2.2),(38.80,0.7),(91.48,1.5),(89.15,1.7)],
 "LogReg(T)": [(24.33,2.1),(72.56,2.1),(74.19,2.8),(24.33,2.1),(72.56,2.1),(74.19,2.8)],
 "SVM(T)": [(51.05,2.0),(78.26,2.6),(78.72,2.3),(51.05,2.0),(78.26,2.6),(78.72,2.3)],
 "LogReg(ST)": [(19.89,1.7),(75.30,2.0),(76.32,2.0),(36.55,2.2),(92.88,0.6),(91.91,2.0)],
 "SVM(ST)": [(23.19,3.5),(80.66,2.3),(79.12,2.1),(46.32,1.1),(94.79,1.2),(92.96,2.0)],
 "Daume": [(40.26,1.1),(82.14,1.9),(81.65,2.4),(55.07,3.0),(91.25,1.1),(89.52,2.2)],
 "Hoffman": [(37.66,2.2),(80.06,2.7),(80.37,2.0),(53.65,3.3),(93.25,1.5),(91.45,1.5)],
 "Gong": [(39.80,2.3),(75.21,1.2),(77.55,1.9),(39.12,1.3),(88.40,1.0),(88.66,1.9)],
 "Chopra": [(None,None),(58.85,None),(None,None),(None,None),(78.21,None),(None,None)],
}

print("== DeCAF minus SURF same row (min) ==")
mins=[]
for r,v in T.items():
    if v[0][0] is None: continue
    for shift,off in [("Amaz",0),("Dslr",3)]:
        d6=v[off+1][0]-v[off][0]; d7=v[off+2][0]-v[off][0]
        mins.append((min(d6,d7),r,shift,d6,d7))
for x in sorted(mins)[:5]: print(x)
print("max min diff etc all >?", min(x[0] for x in mins))

print("\n== S vs ST and S vs T gaps (domain shift proxy) ==")
for clf in ["LogReg","SVM"]:
    for feat,idxAm,idxDs in [("SURF",0,3),("D6",1,4),("D7",2,5)]:
        for shift,idx in [("Amaz",idxAm),("Dslr",idxDs)]:
            S=T[f"{clf}(S)"][idx][0]; Tv=T[f"{clf}(T)"][idx][0]; ST=T[f"{clf}(ST)"][idx][0]
            print(f"{clf} {feat} {shift}: S={S} T={Tv} ST={ST} ST-S={ST-S:.2f} T-S={Tv-S:.2f}")

print("\n== Adaptive (DeCAF) minus plain SVM(ST) same feature/shift ==")
for meth in ["Daume","Hoffman","Gong"]:
    for feat,idxAm,idxDs in [("D6",1,4),("D7",2,5),("SURF",0,3)]:
        for shift,idx in [("Amaz",idxAm),("Dslr",idxDs)]:
            a=T[meth][idx][0]; st=T["SVM(ST)"][idx][0]
            print(f"{meth} {feat} {shift}: {a} - SVM(ST){st} = {a-st:+.2f}")

print("\n== Chopra vs DeCAF rows ==")
for shift, cidx, didx in [("Amaz",1,1),("Dslr",4,4)]:
    chop=T["Chopra"][cidx][0]
    print(shift, "Chopra", chop)
    for r in ["LogReg(S)","SVM(S)","LogReg(T)","SVM(T)","LogReg(ST)","SVM(ST)","Daume","Hoffman","Gong"]:
        print(" ",r, T[r][didx][0], f"diff vs Chopra {T[r][didx][0]-chop:+.2f}")

print("\n== SE approx if +- is SD over 5 splits, unpaired ==")
def se_diff(m1,s1,m2,s2,n=5):
    return math.sqrt(s1*s1/n+s2*s2/n)
for label,a,b in [
 ("Dslr D6 SVM ST-S", T["SVM(ST)"][4], T["SVM(S)"][4]),
 ("Dslr D6 LogReg ST-S", T["LogReg(ST)"][4], T["LogReg(S)"][4]),
 ("Dslr D7 SVM ST-S", T["SVM(ST)"][5], T["SVM(S)"][5]),
 ("Amaz D6 SVM ST-S", T["SVM(ST)"][1], T["SVM(S)"][1]),
 ("Amaz D6 Daume vs SVMST", T["Daume"][1], T["SVM(ST)"][1]),
 ("Dslr D6 Daume vs SVMST", T["Daume"][4], T["SVM(ST)"][4]),
 ("Dslr D6 Gong vs SVMST", T["Gong"][4], T["SVM(ST)"][4]),
]:
    d=a[0]-b[0]; se=se_diff(a[0],a[1],b[0],b[1])
    print(label, f"diff={d:.2f} SE_unpaired={se:.3f} z~{d/se:.2f}")

print("\n== T rows identical check ==")
for r in ["LogReg(T)","SVM(T)"]:
    print(r, T[r][:3]==T[r][3:])

print("\n== GRIM exploration: if test N per split = ? Common Saenko: ? ==")
# Webcam total 795, if train 8/class*31=248, test 547? If train 20/class impossible for some classes (<20)
# Try plausible test sizes and check if mean of 5 integer accuracies rounds to reported
# accuracy per split = 100*k/N_test integers, mean over 5 = 100*Ktotal/(5*N)
# Reported 2dp rounding tolerance 0.005
for N in [795,547,159,638,310,248,500,400,430,465,527,620,715,100,200,155,174,217,279,295,358,377]:
    bad=[]
    for r,v in T.items():
        for (m,s) in v:
            if m is None: continue
            # closest achievable mean
            K=round(m*5*N/100)
            ach=100*K/(5*N)
            if abs(round(ach,2)-m)>1e-9:
                bad.append((r,m,ach))
    print(f"N={N} incompatible count {len(bad)}/54 example {bad[:2]}")
