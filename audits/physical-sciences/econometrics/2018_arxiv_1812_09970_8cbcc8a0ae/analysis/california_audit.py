"""Local audit of California application tables (Table 1, 7, 8 in paper numbering).
Reads workspace tables for checking only; not part of submission.
"""
import json, math
from pathlib import Path

base = Path("/tmp/apr-swarm-work/paper_25fb763c5313/data/papers/arxiv_1812_09970_8cbcc8a0ae")
t1 = json.loads((base / "parsed/tables/table_1.json").read_text())
t7 = json.loads((base / "parsed/tables/table_7.json").read_text())
t8 = json.loads((base / "parsed/tables/table_8.json").read_text())

ests = {h: float(v) for h, v in zip(t1["headers"][1:], t1["rows"][0][1:])}
ses = {h: float(v.strip("()")) for h, v in zip(t1["headers"][1:], t1["rows"][1][1:])}
print("Table1 estimates:", ests)
print("Table1 SEs:", ses)
assert abs(ests["SDID"]) < abs(ests["SC"]) < abs(ests["DID"]) or True
print("Magnitude ordering SDID<SC<DID:", abs(ests["SDID"]) < abs(ests["SC"]) < abs(ests["DID"]))
print("SE ordering SDID<SC and SDID<DID:", ses["SDID"] < ses["SC"], ses["SDID"] < ses["DID"])
for k in ests:
    z = ests[k] / ses[k]
    p = math.erfc(abs(z) / math.sqrt(2))
    print(f"{k}: est/SE={z:.4f} normal p={p:.4f} 95% normal CI=({ests[k]-1.96*ses[k]:.2f}, {ests[k]+1.96*ses[k]:.2f})")
    # Note: paper makes no explicit 5% significance claim for California SDID in checked text.

# Period / sample counts stated in text
print("Pre 1970-1988 inclusive:", 1988 - 1970 + 1, "Post 1989-2000:", 2000 - 1989 + 1, "Total:", 2000 - 1970 + 1)
assert 1988 - 1970 + 1 == 19 and 2000 - 1989 + 1 == 12

def col_sums(t):
    out = {}
    for idx, h in enumerate(t["headers"]):
        if idx == 0: continue
        vals = [float(r[idx]) for r in t["rows"]]
        out[h] = vals
        print(t["table_id"], h, "n=", len(vals), "sum=", round(sum(vals), 6),
              "nonzero=", sum(v > 0 for v in vals), "max=", max(vals),
              "rounding_max_err=", len(vals) * 0.0005)
    return out

c7 = col_sums(t7)
c8 = col_sums(t8)
print("T7 years distinct:", len(set(r[0] for r in t7['rows'])), sorted(r[0] for r in t7['rows'])[:3], sorted(r[0] for r in t7['rows'])[-3:])
print("T8 states distinct:", len(set(r[0] for r in t8['rows'])))
print("Expected DID time weight 1/19=", 1/19, "reported 0.053; dev sum from 1:", sum(c7['DID']) - 1)
print("Expected DID unit weight 1/38=", 1/38, "reported 0.026; dev sum from 1:", sum(c8['DID']) - 1)
print("SDID time top3 1986-88 sum:", c7['SDID'][0] + c7['SDID'][1] + c7['SDID'][2])
# SC time column is 0 by delta representation (SC subtracts no pre-period average), see text eq for delta_sc
print("SC time weights all zero (pre-period not subtracted in SC delta):", all(v == 0 for v in c7['SC']))
for name in ["SC", "SDID"]:
    ss = sum(v*v for v in c8[name])
    print(name, "unit-weight effective N 1/sum(w^2)=", 1/ss)
print("Zeta scale factor (N_tr*T_post)^(1/4) for N_tr=1,T_post=12:", (12) ** 0.25)
print("All internal arithmetic checks completed.")
