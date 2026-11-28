import json
import os
import re
from collections import Counter
import numpy as np
import pymupdf

BASE = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1016_j_techfore_2016_08_019_7082b62116/parsed/tables"
PDF_PATH = "/home/epsilon/Desktop/auto-peer-review/data/papers/10_1016_j_techfore_2016_08_019_7082b62116/raw/paper.pdf"

entries = []
for i in range(4, 21):
    path = os.path.join(BASE, f"table_{i}.json")
    with open(path) as f:
        t = json.load(f)
    for r_idx, r in enumerate(t["rows"]):
        if r_idx == 0 and r[0] == "Rank":
            continue
        rank_s, prob_lbl, soc, occ = r
        rank_s = rank_s.strip()
        if rank_s == "":
            # continuation line
            if entries:
                entries[-1]["occ"] += " " + occ.strip()
            continue
        m = re.match(r"^(\d+)\.$", rank_s)
        if not m:
            print(f"UNUSUAL RANK in table_{i} row {r_idx}: {r}")
            continue
        rank = int(m.group(1))
        parts = prob_lbl.strip().split()
        prob = float(parts[0])
        lbl = int(parts[1]) if len(parts) > 1 else None
        if len(parts) > 2:
            print(f"UNUSUAL PROB_LBL in table_{i} row {r_idx}: {r}")
        entries.append({
            "table": i,
            "page": t["page"],
            "rank": rank,
            "prob": prob,
            "label": lbl,
            "soc": soc.strip(),
            "occ": occ.strip(),
        })

print(f"Parsed entries: {len(entries)}")
ranks = [e["rank"] for e in entries]
print(f"Min rank: {min(ranks)}, Max rank: {max(ranks)}")
expected_ranks = list(range(1, 703))
missing_ranks = set(expected_ranks) - set(ranks)
extra_ranks = set(ranks) - set(expected_ranks)
dup_ranks = [k for k, v in Counter(ranks).items() if v > 1]
print(f"Missing ranks: {missing_ranks}, Extra ranks: {extra_ranks}, Dup ranks: {dup_ranks}")

# Check monotonicity of prob
non_mono = []
for a, b in zip(entries, entries[1:]):
    if b["prob"] < a["prob"]:
        non_mono.append((a["rank"], a["prob"], b["rank"], b["prob"]))
print(f"Non-monotonic prob steps: {len(non_mono)}", non_mono[:10])

# Check SOC codes
socs = [e["soc"] for e in entries]
dup_socs = {k: v for k, v in Counter(socs).items() if v > 1}
bad_socs = [e for e in entries if not re.match(r"^\d{2}-\d{4}$", e["soc"])]
print(f"Duplicate SOCs: {dup_socs}")
print(f"Malformed SOCs: {bad_socs}")

# Check duplicate occupation titles
occs = [e["occ"] for e in entries]
dup_occs = {k: v for k, v in Counter(occs).items() if v > 1}
print(f"Duplicate occupation titles: {dup_occs}")

# Check labels
labelled = [e for e in entries if e["label"] is not None]
print(f"\nTotal hand-labelled entries in appendix tables: {len(labelled)}")
lbl_counts = Counter(e["label"] for e in labelled)
print(f"Label counts: {dict(lbl_counts)}")

# Check risk categories by occupation count
low = [e for e in entries if e["prob"] < 0.3]
med = [e for e in entries if 0.3 <= e["prob"] <= 0.7]
high = [e for e in entries if e["prob"] > 0.7]
high_ge = [e for e in entries if e["prob"] >= 0.7]
med_lt = [e for e in entries if 0.3 <= e["prob"] < 0.7]
at_03 = [e for e in entries if e["prob"] == 0.3]
at_07 = [e for e in entries if e["prob"] == 0.7]
print(f"\nOccupation counts: Low(<0.3)={len(low)}, Med(0.3..0.7)={len(med)}, High(>0.7)={len(high)}")
print(f"Boundary counts: prob==0.3: {len(at_03)}, prob==0.7: {len(at_07)}")

# Check in-sample performance of reported probs against hand labels
y_true = np.array([e["label"] for e in labelled])
p_hat = np.array([e["prob"] for e in labelled])
# Compute AUC
pos = p_hat[y_true == 1]
neg = p_hat[y_true == 0]
auc = np.mean((pos[:, None] > neg[None, :]) + 0.5 * (pos[:, None] == neg[None, :]))
ll = np.sum(y_true * np.log(p_hat) + (1 - y_true) * np.log(1 - p_hat))
print(f"\nIn-sample on {len(labelled)} hand-labelled occupations (using reported appendix probs):")
print(f"  AUC = {auc:.4f}")
print(f"  Sum log-likelihood (natural log) = {ll:.4f}, mean per obs = {ll/len(labelled):.4f}")
print(f"  Sum log-likelihood (log2) = {ll/np.log(2):.4f}")
print(f"  Misclassified (threshold 0.5):")
for e in labelled:
    if (e["label"] == 1 and e["prob"] < 0.5) or (e["label"] == 0 and e["prob"] >= 0.5):
        print(f"    Rank {e['rank']}: prob={e['prob']}, label={e['label']}, {e['soc']} {e['occ']}")

print("\nAll labelled occupations:")
for e in labelled:
    print(f"  Rank {e['rank']:3d}: prob={e['prob']:6.4f}, label={e['label']}, {e['soc']} {e['occ']}")
