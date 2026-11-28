import json
import math
import re
from pathlib import Path

WS = Path("/home/epsilon/Desktop/auto-peer-review/data/papers/10_1257_aer_20181169_2fe1867c36")
PAPER_MD = (WS / "parsed" / "paper.md").read_text(encoding="utf-8", errors="replace")

print("=== 1. TABLE 1 INTEGER DENOMINATOR & PERCENTAGE CHECK ===")
# Table 1:
# Papers using TWFE: 2010=5, 2011=14, 2012=14, Total=33
# % of published papers: 5.2%, 12.2%, 11.2%, 9.8% (text says Total=337)
# % of empirical papers, excluding lab experiments: 12.8%, 23.0%, 19.2%, 19.1%

twfe_counts = [5, 14, 14]
pub_pcts = [5.2, 12.2, 11.2]
emp_pcts = [12.8, 23.0, 19.2]

def find_valid_denoms(k, pct):
    valid = []
    for n in range(1, 500):
        if round(100.0 * k / n, 1) == pct:
            valid.append(n)
    return valid

pub_denoms = [find_valid_denoms(k, p) for k, p in zip(twfe_counts, pub_pcts)]
print("Valid published paper counts per year:", pub_denoms)
valid_pub_triples = [
    (a, b, c) for a in pub_denoms[0] for b in pub_denoms[1] for c in pub_denoms[2]
    if a + b + c == 337
]
print("Triples summing to 337:", valid_pub_triples)
print(f"Total 33/337 = {100*33/337:.4f}% (reported 9.8%)")

emp_denoms = [find_valid_denoms(k, p) for k, p in zip(twfe_counts, emp_pcts)]
print("Valid empirical paper counts per year:", emp_denoms)
valid_emp_triples = [
    (a, b, c, a+b+c, round(100*33/(a+b+c), 1))
    for a in emp_denoms[0] for b in emp_denoms[1] for c in emp_denoms[2]
    if round(100*33/(a+b+c), 1) == 19.1
]
print("Empirical triples matching 19.1% total:", valid_emp_triples)

print("\n=== 2. WEB APPENDIX DETAILED LITERATURE REVIEW (33 PAPERS) vs TABLE 1 & TABLE 2 ===")
start_idx = PAPER_MD.index("[sec:detailed_literature_review]")
end_idx = PAPER_MD.index("[sec:proofs_2]")
lit_text = PAPER_MD[start_idx:end_idx]

# Clean out markdown section headers and page numbers to split by numbered items 1. .. 33.
# Let's extract each item carefully by matching `\n(?:## )?(\d+)\. `
lines = lit_text.splitlines()
cleaned = []
for ln in lines:
    if ln.startswith("[sec:"):
        continue
    if re.fullmatch(r"\d{1,2}", ln.strip()): # page number
        continue
    cleaned.append(ln)
clean_text = "\n".join(cleaned)

# Split into entries 1..33
# Note: in items 25 and 31, "Regression\n## 1. The stable groups..." got split as a false heading "## 1."
# So match numbers followed by Author name (capital letter, not "The stable")
pattern = re.compile(r"(?:^|\n)(?:## )?(\d+)\.\s+(?!The stable)([A-Z][^\n]+(?:\n(?!(?:## )?\d+\.\s+(?!The stable)[A-Z]).*)*)")
entries = []
for m in pattern.finditer(clean_text):
    num = int(m.group(1))
    body = m.group(2).replace("\n## 1. ", " 1. ")
    entries.append((num, body))

print(f"Parsed {len(entries)} literature review entries. Numbers:", [e[0] for e in entries])

year_counts = {}
design_counts = {"sharp": 0, "fuzzy": 0, "other": 0}
stable_counts = {"yes": 0, "presumably_yes": 0, "presumably_no": 0, "no": 0, "other": 0}
method_counts = {}

for num, body in entries:
    flat = " ".join(body.split())
    ym = re.search(r"\((201[0-2])\)", flat[:120])
    yr = ym.group(1) if ym else "UNKNOWN"
    year_counts[yr] = year_counts.get(yr, 0) + 1

    # Design
    if re.search(r"sharp design", flat, re.I):
        des = "sharp"
    elif re.search(r"fuzzy design", flat, re.I):
        des = "fuzzy"
    else:
        des = "other"
    design_counts[des] += 1

    # Stable groups
    if re.search(r"stable groups assumption is presumably not satis", flat, re.I):
        st = "presumably_no"
    elif re.search(r"stable groups assumption is presumably satis", flat, re.I):
        st = "presumably_yes"
    elif re.search(r"stable groups assumption is not satis|stable groups assumption is not applicable", flat, re.I):
        st = "no"
    elif re.search(r"stable groups assumption is satis", flat, re.I):
        st = "yes"
    else:
        st = "other"
    stable_counts[st] += 1

    # Extract regression classification sentence
    reg_m = re.search(r"(This regression|These regressions)[^.]*\.", flat)
    reg_desc = reg_m.group(0) if reg_m else "NOT FOUND"
    print(f"#{num:2d} ({yr}) | {des:5s} | {st:14s} | {reg_desc}")

print("\nYear counts from Appendix:", year_counts, "(Table 1: 2010=5, 2011=14, 2012=14)")
print("Design counts from Appendix:", design_counts, "(Table 2 Panel B: Sharp=26, Fuzzy=7)")
print("Stable groups counts from Appendix:", stable_counts, "(Table 2 Panel C: Yes=12, PresYes=14, PresNo=5, No=2)")

print("\n=== 3. TABLE 3 (GENTZKOW ET AL. 2011) & SECTION 6.2 CHECKS ===")
# Weights:
# beta_fe: 6,212 positive, 4,161 negative -> total = 10,373
fe_pos, fe_neg = 6212, 4161
print(f"FE weights: total={fe_pos+fe_neg}, neg%={100*fe_neg/(fe_pos+fe_neg):.2f}% (text: 40%)")
# beta_fd: 5,472 positive, 4,605 negative -> total = 10,077
fd_pos, fd_neg = 5472, 4605
print(f"FD weights: total={fd_pos+fd_neg}, neg%={100*fd_neg/(fd_pos+fd_neg):.2f}% (text: 46%)")

# DID_M vs beta_fd: 0.0043 vs 0.0026
# Text: "DID_M is 66% larger than beta_fd"
# Check range with rounding: 0.00425..0.00435 / 0.00255..0.00265 - 1
print(f"DID_M / beta_fd - 1: rounded={100*(0.0043/0.0026 - 1):.2f}%, range=[{100*(0.00425/0.00265 - 1):.2f}%, {100*(0.00435/0.00255 - 1):.2f}%]")
# Placebo subsample share: 13221 / 16872
print(f"Placebo subsample share: {13221}/{16872} = {100*13221/16872:.2f}% (text: almost 80%)")
# Table 3 t-stats (coef / se):
t3 = [
    ("beta_fd", 0.0026, 0.0009, 15627),
    ("beta_fe", -0.0011, 0.0011, 16872),
    ("DID_M", 0.0043, 0.0015, 16872),
    ("DID_M^pl", -0.0009, 0.0016, 13221),
    ("DID_M_pl_sub", 0.0045, 0.0019, 13221),
]
for name, est, se, n in t3:
    print(f"  Table 3 {name:12s}: est={est:+.4f}, se={se:.4f}, t={est/se:+.2f}, N={n}")

print("\n=== 4. TABLE 4 (VELLA & VERBEEK 1998) & SECTION 6.3 CHECKS ===")
# Weights: 820 positive, 196 negative
u_pos, u_neg = 820, 196
print(f"Union FE weights: total={u_pos+u_neg}, neg%={100*u_neg/(u_pos+u_neg):.2f}%")
# Sample sizes: 4360 / 8 = 545 workers! 3815 / 7 = 545!
print(f"Union N: 4360/8={4360/8}, 3815/7={3815/7}, 3101/545={3101/545:.3f}, 2458/545={2458/545:.3f}, 1881/545={1881/545:.3f}")
# Joiners vs leavers: 0.059 (0.053) vs 0.021 (0.044), diff = 0.038, text t-stat = 0.55
diff_jl = 0.059 - 0.021
se_jl_indep = math.sqrt(0.053**2 + 0.044**2)
print(f"Joiners-Leavers diff={diff_jl:.4f}, indep SE={se_jl_indep:.4f}, t_indep={diff_jl/se_jl_indep:.2f} (text: 0.55)")
# Table 4 t-stats:
t4 = [
    ("beta_fe", 0.107, 0.030, 4360),
    ("beta_fd", 0.060, 0.032, 3815),
    ("DID_M", 0.041, 0.034, 3815),
    ("DID_M^pl", 0.094, 0.038, 3101),
    ("DID_M^{pl,2}", -0.041, 0.030, 2458),
    ("DID_M^{pl,3}", -0.004, 0.033, 1881),
]
for name, est, se, n in t4:
    print(f"  Table 4 {name:12s}: est={est:+.3f}, se={se:.3f}, t={est/se:+.2f}, N={n}")
# Check DID_M^pl t-stat range for 0.094/0.038 (text says 2.49):
print(f"  DID_M^pl t-stat range: [{0.0935/0.0385:.2f}, {0.0945/0.0375:.2f}] (text: 2.49)")

print("\n=== 5. WEB APPENDIX 2.2 (ENIKOLOPOV ET AL. 2011) CHECKS ===")
en_pos, en_neg = 918, 1020
print(f"Enikolopov weights: total={en_pos+en_neg}, pos%={100*en_pos/(en_pos+en_neg):.1f}% (text 47.4%), neg%={100*en_neg/(en_pos+en_neg):.1f}% (text 52.6%)")
