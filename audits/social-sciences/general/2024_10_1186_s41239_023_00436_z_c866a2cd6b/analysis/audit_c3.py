N=66
items = {
 "aims 92.4":92.4, "incl/excl 77.3":77.3, "years 87.9":87.9,
 "exact search 68.2":68.2, "some words 25.8 (n17)":25.8,
 "1-2 databases 31.8":31.8, "no IRR findings 51.5":51.5,
 "exact coding 24.2":24.2, "no QA 45.5":45.5, "no limitations 34.8":34.8,
 "no IRR-agreement discussion 43.9 (n29)":43.9,
 "crit-low-to-med 65":65.0, "digital tool nonreport 51.5 (n34)":51.5,
}
print("== GRIM: nearest k/N rounds to reported (1dp, except 65% 0dp) ==")
for name,p in items.items():
    dp = 0 if p==65.0 else 1
    ks=[k for k in range(N+1) if round(100*k/N,dp)==p]
    kbest=min(range(N+1), key=lambda k: abs(100*k/N-p))
    print(f"{name:45s} reported={p:5.1f}  k matching={ks}  closest k={kbest} -> {100*kbest/N:.4f}%")
print()
print("== mean GRIM: scores are multiples of 0.5 (10 items x 0/0.5/1); total must be x.0 or x.5 ==")
for tot2 in range(0, 2*10*N+1):
    tot=tot2/2
    if round(tot/N,2)==6.57:
        print(f"total={tot} mean={tot/N:.6f} rounds to {round(tot/N,2)}")
print("6.57*66 =",6.57*66)
print()
print("== 65% critically low..medium (score<=7) vs mean feasibility ==")
# 43 reviews <=7 (65.15% -> 65%), 23 reviews >=7.5 ; total score needed 433.5
tot=433.5
for nlow in [42,43,44]:
    print(f"low-group n={nlow} ({100*nlow/N:.2f}%): need high-group avg if low avg=7.0: {(tot-7*nlow)/(N-nlow):.3f}; if low avg=5.0: {(tot-5*nlow)/(N-nlow):.3f} (must be in [7.5,10])")
print()
print("== inter-rater discrepancy ==")
print(f"Findings 51.5% -> {round(0.515*66)} reviews; Discussion 43.9% n=29 -> {100*29/66:.4f}%")
print(f"difference = {34-29} reviews = {100*5/66:.2f} pp")
print()
print("== mean bounds from item Yes/No marginals (10 items) ==")
# lower bound: score fraction >= Yes fraction (Partly>=0, unknown item>=0)
yes = {"aims":61,"incl":51,"years":58,"search_exact":45,"databases_pass(>2)":45,"IRR_pass":32,"coding_exact":16,"QA_done":36,"limitations_done":43}
print("sum Yes fractions (9 items, QA excl N/A boost, 10th item=0):", sum(yes.values())/N)
# upper bound per item: Yes + 0.5*Partly_max ; for No-known items max=pass count/66; search exact known Partly=17
up = {"aims":1.0,"incl":1.0,"years":1.0,"search":(45+0.5*17)/66,"databases":45/66,"IRR":32/66,"coding":(16+0.5*50)/66,"QA":1.0,"limitations":43/66,"item10":1.0}
print("optimistic upper bound sum:", sum(up.values()))
print()
print("== conference 8% of n=12 ==", 1/12*100)
print("== N/A=1 inflation: each N/A review adds 1/66=",1/66,"to mean vs scoring 0; 8 scoping reviews alone =",8/66)
