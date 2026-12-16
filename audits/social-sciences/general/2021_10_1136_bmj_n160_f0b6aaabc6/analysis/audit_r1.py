"""Round-1 audit checks for PRISMA 2020 explanation and elaboration (BMJ n160).
Local scratch script: reads workspace parsed files; not part of submission.
"""
import json, math, re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
text = (root / "parsed/paper.md").read_text()

def p_from_ci(est, lo, hi, log=False):
    if log:
        est, lo, hi = math.log(est), math.log(lo), math.log(hi)
    se = (hi - lo) / (2 * 1.959964)
    z = est / se
    p = math.erfc(abs(z) / math.sqrt(2))
    return se, z, p

print("== Forensics sample_drift flag flg_d2105f9f74b7 ==")
for label, needle in [
    ("Item 20b (aspirin/major bleeding, ref 194)", "159,086 patients"),
    ("Item 20c (corticosteroids/ventilation, ref 195)", "only 401 patients (120 deaths)"),
]:
    i = text.find(needle)
    print(label, "found:", i >= 0, "| context:", text[max(0,i-120):i+120].replace("\n", " ")[:240])
print("Different checklist items (20b vs 20c), different interventions/outcomes, different source refs -> cross-example comparison, not attrition in one cohort.")

print("\n== Statcheck recomputation from reported 95% CIs (Wald) ==")
cases = [
    ("Item 20b RR 1.46 [1.30,1.64] reported p<0.00001", 1.46, 1.30, 1.64, True),
    ("Item 20c ratio OR 4.34 [1.46,12.91] reported P=0.008", 4.34, 1.46, 12.91, True),
    ("Item 20c age ratio OR 1.02 [0.63,1.65] reported P=0.94", 1.02, 0.63, 1.65, True),
    ("Item 20c sex ratio OR 1.07 [0.58,1.98] reported P=0.84", 1.07, 0.58, 1.98, True),
    ("Item 21 MD -0.60 [-0.89,-0.31] reported P<0.001", -0.60, -0.89, -0.31, False),
    ("Item 21 MD -0.70 [-1.01,-0.39] reported P<0.001", -0.70, -1.01, -0.39, False),
]
for name, e, lo, hi, lg in cases:
    se, z, p = p_from_ci(e, lo, hi, lg)
    print(f"{name}: SE={se:.4f} z={z:.2f} recomputed p={p:.4g}")

print("\n== Derived quantities ==")
print(f"Item 20b: (1.46-1)*100 = {(1.46-1)*100:.1f}% relative increase (reported 46%)")
print(f"Item 20b: 1/0.00077 = {1/0.00077:.1f}; 100/1295 = {100/1295:.5f}% (reported ARI 0.077%, NNTH 1295; consistent within rounding)")
print(f"Item 20a tally: 5 low + 3 unclear + 1 high = {5+3+1} (reported 9 RCTs)")
print(f"Item 21 tally: 89 + 94 = {89+94} (reported 183 patients)")
print(f"Item 16a example flow: 1333 -> 1092 -> 34 -> 6 (monotone decreasing, plausible)")

print("\n== Checklist structure ==")
items = re.findall(r"^### Item (\d+[a-z]?)", text, flags=re.M)
base = sorted(set(re.sub(r"[a-z]$", "", x) for x in items), key=int)
print(f"Item headings={len(items)}; unique base items={len(base)}: {base} (paper claims 27-item checklist)")

print("\n== Percentage scan ==")
over = [(m.group(0), text[max(0,m.start()-60):m.start()+60]) for m in re.finditer(r"(\d+(?:\.\d+)?)\s*%", text) if float(m.group(1)) > 100]
print("Percentages >100%:", over if over else "none")

print("\n== Table 1 ( databases, Jay et al. exemplar) ==")
tbl1 = json.loads((root/"parsed/tables/tbl1.json").read_text())
print(f"rows={len(tbl1['rows'])}; coverage entries present for {sum(1 for r in tbl1['rows'] if r[1])} databases; interfaces (Ovid/EBSCOhost/ProQuest Central) have blank coverage by design (they are platforms, not databases)")

print("\n== Table 2 GRIM (female % must be attainable by an integer count) ==")
tbl2 = json.loads((root/"parsed/tables/tbl2.json").read_text())
gr_fail = []
ns = []
for r in tbl2["rows"]:
    if not r[0]:
        continue
    n = int(r[3].replace("\u2009","").replace(" ","").replace(",",""))
    ns.append(n)
    pct = float(r[6])
    ok = any(round(100*k/n) == pct for k in range(n+1))
    print(f"{r[0]:22s} n={n:7d} female={pct:.0f}% GRIM feasible={ok}")
    if not ok:
        gr_fail.append(r[0])
print(f"GRIM failures: {gr_fail}; sample sizes min={min(ns)} max={max(ns)} (no totals asserted in caption)")

print("\n== Table 3 overall-vs-domain logic ==")
tbl3 = json.loads((root/"parsed/tables/tbl3.json").read_text())
order = {"Low risk":0, "Some concerns":1, "High risk":2, "Not applicable":-1}
inv = {0:"Low risk",1:"Some concerns",2:"High risk"}
for r in tbl3["rows"]:
    mx = inv[max(order[d] for d in r[1:7])]
    print(f"{r[0]:12s} worst domain={mx:13s} overall(selection)={r[7]:15s} overall(consumption)={r[8]}")
print("Note: 'Not applicable' overall entries correspond to the result not being available for that study (e.g. Stubbs 2001 selection, others consumption), not a domain-logic contradiction.")

print("\nDone.")
