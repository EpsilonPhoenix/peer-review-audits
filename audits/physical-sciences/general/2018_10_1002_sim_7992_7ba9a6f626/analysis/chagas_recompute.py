import math

# Hardcoded inputs extracted from the paper's Chagas worked example (Section 5.1)
# Brasil validation: n=138, events=24, Nagelkerke R2_app=0.48, prevalence quoted 0.174
# New model: p=24 (14 original + 10 new)
n_val = 138
E_val = 24
nagel = 0.48
p = 24
phi_paper = 0.174

prev_exact = E_val / n_val
print(f"prevalence exact 24/138 = {prev_exact:.6f} (paper 0.174)")

# Eq (12): ln Lnull = E ln(E/n) + (n-E) ln(1-E/n)
lnLnull = E_val * math.log(E_val / n_val) + (n_val - E_val) * math.log(1 - E_val / n_val)
print(f"lnLnull Eq12 = {lnLnull:.5f} (paper -63.761)")

# Eq (23): max(R2_CS_app) = 1 - exp(2 lnLnull / n)
maxR2_exact = 1 - math.exp(2 * lnLnull / n_val)
print(f"maxR2 exact = {maxR2_exact:.6f} (paper rounded 0.60)")

# Eq (15): R2_CS_app = Nagelkerke * max
r2_exact = nagel * maxR2_exact
r2_paper = nagel * 0.60
print(f"R2_CS_app exact = {r2_exact:.6f}; with paper rounded max 0.60 = {r2_paper:.6f} (paper 0.288)")

def n_eq11(SVH, R2):
    return p / ((SVH - 1) * math.log(1 - R2 / SVH))

# Criterion (i): SVH=0.90, paper R2=0.288
n_i = n_eq11(0.90, 0.288)
print(f"criterion (i) Eq11 SVH=0.90 R2=0.288: n={n_i:.2f} ceil={math.ceil(n_i)} (paper 622.31 -> 623)")
print(f"  [full-precision R2={r2_exact:.6f}: n={n_eq11(0.90, r2_exact):.2f}]")

# Criterion (ii): Eq (26) SVH >= R2adj / (R2adj + delta*max), delta=0.05
svh_ii_paper = 0.288 / (0.288 + 0.05 * 0.60)
print(f"criterion (ii) Eq26 SVH threshold (paper inputs) = {svh_ii_paper:.6f} (paper 0.906)")
print(f"  identity check Nag/(Nag+delta) = {nagel/(nagel+0.05):.6f}")
n_ii = n_eq11(0.906, 0.288)
print(f"criterion (ii) Eq11 SVH=0.906 R2=0.288: n={n_ii:.2f} ceil={math.ceil(n_ii)} (paper 667.41 -> 668)")
print(f"  [unrounded SVH={svh_ii_paper:.6f}: n={n_eq11(svh_ii_paper, 0.288):.2f}; full-precision: n={n_eq11(nagel/(nagel+0.05), r2_exact):.2f}]")

# Criterion (iii): Eq (27) n = (1.96/delta)^2 * phi*(1-phi), delta=0.05
for phi, label in [(phi_paper, "paper phi=0.174"), (prev_exact, "exact phi=24/138")]:
    n_iii = (1.96**2) * phi * (1 - phi) / 0.05**2
    print(f"criterion (iii) Eq27 {label}: n={n_iii:.2f} ceil={math.ceil(n_iii)} (paper 220.85 -> 221)")

# Step 6: minimum = max(623, 668, 221); events and EPP
n_min = 668
events = n_min * phi_paper
print(f"minimum n=668 events=668*0.174={events:.3f} (paper 116.2) EPP={events/p:.4f} (paper 4.84)")
print(f"with exact prevalence: events={n_min*prev_exact:.3f} EPP={n_min*prev_exact/p:.4f}")

# Forensics flag triage context (separate sections, not the Chagas example):
# 96 individuals is Eq27 hypothetical at phi=0.5, delta=0.1: (1.96^2)*0.25/0.01
print(f"Eq27 hypothetical phi=0.5 delta=0.1: n={(1.96**2)*0.5*0.5/0.1**2:.2f} -> 96 (unrelated to Chagas n=668)")
