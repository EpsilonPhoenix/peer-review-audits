import json, subprocess, pathlib, sys

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_25fb763c5313/data/papers/arxiv_1812_09970_8cbcc8a0ae")
paper = (ROOT / "parsed/paper.md").read_text()
lines = paper.splitlines()

def line_containing(substr):
    hits = [ln.strip() for ln in lines if substr in ln]
    assert hits, f"not found: {substr!r}"
    return hits[0]

def lines_containing(substr):
    hits = [ln.strip() for ln in lines if substr in ln]
    assert hits, f"not found: {substr!r}"
    return hits

def anchor_from_line(substr, location, kind="text"):
    q = line_containing(substr)
    assert q in paper
    return {"exact_quote": q, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def anchor_sub(substr, location, kind="text"):
    assert substr in paper, f"substring not found: {substr!r}"
    return {"exact_quote": substr, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

def run_script(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout.rstrip("\n")

script1 = r'''
# Table 2 (CPS placebo simulations): RMSE and bias in order SDID, SC, DID, MC, DIFP.
# Numbers are hardcoded exactly as printed in Table 2 (Baseline, Hours, U-rate rows).
estimators = ["SDID", "SC", "DID", "MC", "DIFP"]
rows = {
    "Baseline": ([0.028, 0.037, 0.049, 0.035, 0.032], [0.010, 0.020, 0.021, 0.015, 0.007]),
    "Hours":    ([0.190, 0.203, 0.206, 0.185, 0.197], [0.111, -0.049, 0.085, 0.100, 0.099]),
    "U-rate":   ([0.191, 0.184, 0.353, 0.247, 0.187], [0.100, 0.080, 0.304, 0.187, 0.078]),
}
for label, (rmse, bias) in rows.items():
    i_rmse = rmse.index(min(rmse))
    i_bias = min(range(5), key=lambda i: abs(bias[i]))
    rank_bias = sorted(abs(b) for b in bias).index(abs(bias[0])) + 1
    print(f"{label}: lowest RMSE is {estimators[i_rmse]} {min(rmse):.3f} (SDID {rmse[0]:.3f}); "
          f"smallest |bias| is {estimators[i_bias]} {bias[i_bias]:.3f} (SDID {bias[0]:.3f}, rank {rank_bias} of 5 by |bias|)")
'''.strip()

script2 = r'''
# Year counts stated in the text vs panel lengths T stated in Tables 2 and 3.
cps_inclusive = 2019 - 1979 + 1
pwt_inclusive = 2007 - 1959 + 1
print(f"CPS: 1979 to 2019 inclusive is {cps_inclusive} years, but stated T=40 (excess {cps_inclusive-40}); 1979 with T=40 ends in {1979+40-1}")
print(f"PWT: 1959 to 2007 inclusive is {pwt_inclusive} years, but stated T=48 (excess {pwt_inclusive-48}); 1959 with T=48 ends in {1959+48-1}")
print(f"California check (inclusive counting used elsewhere): 1970 to 2000 is {2000-1970+1} years = 19 pre + 12 post = {19+12}")
'''.strip()

script3 = r'''
# Table 5 counts (number of 1s among the 50 states), counted directly from Table 5.
# Rows: Minimum Wage, Unrestricted Open Carry, Abortion. Cap in the footnote is at most 10 treated of 50.
from math import comb
counts = {"Minimum Wage": 7, "Unrestricted Open Carry": 24, "Abortion": 18}
N, cap = 50, 10
print(f"Cap as share of states: {cap}/{N} = {cap/N:.2f}")
for name, k in counts.items():
    p = k / N
    var_max = N * p * (1 - p)  # largest possible Var(sum of independent Bernoulli) with mean sum = k
    hom_tail = sum(comb(N, i) * p**i * (1 - p) ** (N - i) for i in range(cap + 1, N + 1))
    if k > cap:
        a = k - cap
        cantelli = var_max / (var_max + a * a)  # Cantelli bound on P(K <= cap), using var_max (conservative)
        print(f"{name}: {k}/{N} prevalence {p:.2f}; if fitted probabilities sum to {k}, P(K>{cap}) >= {1-cantelli:.4f} (Cantelli, conservative); homogeneous-pi illustration P(K>{cap}) = {hom_tail:.4f}")
    else:
        print(f"{name}: {k}/{N} prevalence {p:.2f}; expected count {k} is below cap {cap}; homogeneous-pi illustration P(K>{cap}) = {hom_tail:.4f}")
'''.strip()

script4 = r'''
# Table 6 row labels (in printed order) and the Table 2 / Table 3 row labels they are said to correspond to.
# "No Correlation" in Table 6 is "No Corr" in Table 2. "Random" occurs in both Table 2 (CPS) and Table 3 (PWT).
table6_labels = ["Baseline", "No Correlation", "No M", "No F", "Only noise", "No noise",
                 "Gun Law", "Abortion", "Random", "Hours", "U-rate", "T_post=1", "N_tr=1",
                 "T_post=N_tr=1", "Resample N=200", "Resample N=400", "Democracy", "Education", "Random"]
tables23_labels = {"Baseline", "No Corr", "No M", "No F", "Only Noise", "No Noise", "Gun Law",
                   "Abortion", "Random", "Hours", "U-rate", "T_post=1", "N_tr=1",
                   "T_post=N_tr=1", "Democracy", "Education"}
src_norm = {x.lower() for x in tables23_labels}
extra = [x for x in table6_labels if x.lower() not in src_norm and x != "No Correlation"]
print(f"Table 6 labels with no row in Table 2 or Table 3: {extra}")
print(f"'Random' occurs {table6_labels.count('Random')} times in Table 6")
print("First 'Random' row (CPS design): SC 0.025, SC(reg) 0.031, DIFP 0.027, DIFP(reg) 0.035")
print("Second 'Random' row (PWT design): SC 0.046, SC(reg) 0.047, DIFP 0.045, DIFP(reg) 0.046")
'''.strip()

out1, out2, out3, out4 = run_script(script1), run_script(script2), run_script(script3), run_script(script4)
print(out1); print("---"); print(out2); print("---"); print(out3); print("---"); print(out4)

tickets = [
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Broad claim of excellent bias and RMSE across outcomes contradicted by Hours and U-rate rows",
        "headline": "For hours and unemployment outcomes, the new method is not the most accurate or least biased, despite a broad claim that it excels across outcomes.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            anchor_sub("we find that SDID has excellent performance relative to the benchmarks ---both in terms of bias",
                       "Placebo Studies, Simulation Results"),
            anchor_sub("the outcome (from average of log wages to average hours and unemployment rate)",
                       "Placebo Studies, Simulation Results"),
            anchor_from_line("| Baseline | 0.992", "Table 2, Baseline row", kind="table"),
            anchor_from_line("| Hours | 0.789", "Table 2, Hours row", kind="table"),
            anchor_from_line("| U-rate | 0.752", "Table 2, U-rate row", kind="table"),
        ],
        "summary": (
            "The text says the new method (SDID) has excellent performance on both bias and root-mean-squared error and that this "
            "holds when the outcome is changed from log wages to hours and the unemployment rate. Its own Table 2 does not show that "
            "for those two outcomes. For Hours, matrix completion has the lowest error (0.185 versus SDID 0.190) and SDID has the "
            "largest bias in absolute value of the five methods (0.111, versus 0.049 for synthetic control). For the unemployment rate, "
            "synthetic control has the lowest error (0.184 versus SDID 0.191) and two other methods have smaller bias than SDID. "
            "Even in the baseline wage row, SDID does not have the smallest bias (0.010 versus 0.007 for the fixed-effects synthetic "
            "control variant). The baseline and Penn World Table rankings are not overturned by this, but the claim that excellent "
            "bias and error performance carries over across the outcome choices is overstated."
        ),
        "math_or_logic_trace": (
            "Verification script hardcodes the Table 2 Baseline, Hours and U-rate RMSE/bias rows (order SDID, SC, DID, MC, DIFP) and "
            "computes the argmin of RMSE and of |bias| in each row. Baseline: lowest RMSE is SDID 0.028 but smallest |bias| is DIFP "
            "0.007, not SDID 0.010. Hours: lowest RMSE is MC 0.185 (SDID 0.190) and SDID bias 0.111 ranks 5th of 5 by |bias| "
            "(SC -0.049 is smallest). U-rate: lowest RMSE is SC 0.184 (SDID 0.191) and smallest |bias| is DIFP 0.078 (SDID 0.100, "
            "rank 3 of 5). Hence the sentence claiming excellent performance in both bias and RMSE across designs varying the outcome "
            "is contradicted for the two alternative-outcome rows of Table 2."
        ),
        "verification_script": script1,
        "verification_stdout": out1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Stated CPS and Penn World Table year ranges contain one more year than the stated panel lengths",
        "headline": "Both simulation studies name one more calendar year than their stated number of years.",
        "impact_tier": "minor",
        "claim_ids": ["C3", "C4"],
        "direction": "weakens",
        "anchors": [
            anchor_sub("for the years 1979 to 2019", "Current Population Survey Placebo Study, The Data Generating Process"),
            anchor_sub("The full dataset has $N=50$, $T=40$, and outcomes are normalized to have mean zero and unit variance.",
                       "Table 2 caption"),
            anchor_sub("for $T = 48$ consecutive years, starting from 1959;", "Penn World Table Placebo Study"),
            anchor_sub("we end the dataset in 2007 because we do not want the treatment period to coincide with the Great Recession.",
                       "Penn World Table Placebo Study"),
        ],
        "summary": (
            "The CPS simulation is described as using years 1979 to 2019, which is 41 calendar years counted inclusively, but the "
            "panel is stated to have T=40 periods. The Penn World Table simulation is described as 48 consecutive years starting in "
            "1959 and ending in 2007, which is 49 years counted inclusively. Inclusive counting is how the California application is "
            "counted elsewhere in the paper (1970 to 2000 is 31 years = 19 pre-treatment + 12 post-treatment), so one year in each "
            "simulation is apparently dropped, added, or mis-stated without explanation. The tables themselves use the stated T "
            "values consistently in their calculations, so this reporting inconsistency does not by itself overturn the rankings, "
            "but a reader cannot tell which endpoint year was actually used."
        ),
        "math_or_logic_trace": (
            "Inclusive year count = last - first + 1. CPS: 2019 - 1979 + 1 = 41, versus stated T=40 (excess 1); a 40-year panel "
            "starting in 1979 would end in 1979+40-1 = 2018. Penn World Table: 2007 - 1959 + 1 = 49, versus stated T=48 (excess 1); "
            "a 48-year panel starting in 1959 would end in 1959+48-1 = 2006. The verification script prints these three counts, "
            "including the California check 2000-1970+1 = 31 = 19+12, confirming inclusive counting is the paper's convention elsewhere."
        ),
        "verification_script": script2,
        "verification_stdout": out2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "identification_flaw",
        "severity": "low",
        "title": "Cap on treated units transforms the calibrated assignment probabilities; Penn World Table assignment indicators are never defined",
        "headline": "Limiting the number of treated units changes the assignment process from the one described in the main text.",
        "impact_tier": "minor",
        "claim_ids": ["C3", "C4"],
        "direction": "weakens",
        "anchors": [
            anchor_from_line("Bernoulli", "Current Population Survey Placebo Study, The Data Generating Process, assignment equation"),
            anchor_sub("we restrict the maximal number of treated units (either to $10$ or $1$)",
                       "Current Population Survey Placebo Study, assignment footnote"),
            anchor_sub("we choose the maximal allowed number of treated units from those selected in the first step uniformly at random.",
                       "Current Population Survey Placebo Study, assignment footnote"),
            anchor_from_line("| State | Minimum Wage", "Table 5, State Regulations, header row", kind="table"),
            anchor_sub("based on predicting Penn World Table indicators of democracy and education respectively.",
                       "Penn World Table Placebo Study"),
            anchor_sub("For the placebo studies we use three indicators $D_i$ to estimate the assignment model via",
                       "Placebo Study Details (appendix)"),
        ],
        "summary": (
            "The main text describes treatment assignment as independent Bernoulli draws with probabilities from a logistic model "
            "calibrated to state laws, but a footnote then caps the number of treated units at 10 by randomly subsampling from those "
            "drawn. Counting Table 5, the laws are present in 7 of 50 states (minimum wage), 24 of 50 (unrestricted open carry) and "
            "18 of 50 (abortion), so a cap of 10 (20 percent) sits well below the gun-law and abortion-law frequencies the assignment "
            "is meant to reflect. For those two laws the cap binds in the large majority of draws, the treated count is essentially "
            "fixed at 10, and the effective inclusion probabilities are the subsampled ones, not the logistic probabilities in the "
            "main equation; no treated-count or effective-probability summaries are reported. Separately, the Penn World Table "
            "assignment is said to be based on democracy and education indicators, but neither indicator is defined anywhere (no "
            "source, year, or threshold), and the appendix section on placebo-study details lists only the three CPS law indicators. "
            "Because every method in a given row faces the same assignment draws, this does not by itself overturn the within-row "
            "rankings, but the calibrated-assignment description and comparisons across assignment laws are not as stated or "
            "reproducible."
        ),
        "math_or_logic_trace": (
            "Table 5 counts hardcoded in the script: Minimum Wage 7/50, Unrestricted Open Carry 24/50, Abortion 18/50; cap rate "
            "10/50 = 0.20. Under the usual intercept-included logistic calibration the fitted probabilities sum to the indicator "
            "count k, so the pre-cap expected treated count is k. For open carry k=24 the maximum possible variance of the treated "
            "count given mean 24 is 50*0.48*0.52 = 12.48, and Cantelli's inequality bounds P(K<=10) <= 12.48/(12.48+14^2) = 0.0599, "
            "so the cap binds with probability at least 0.94 regardless of how heterogeneous the fitted probabilities are; the "
            "homogeneous-pi illustration gives 0.99996. For abortion k=18 the same bound gives P(K>10) >= 0.8475 (homogeneous "
            "illustration 0.9889). Minimum wage (k=7) is below the cap in expectation. The script prints these counts and bounds. "
            "The Penn World Table part follows by inspection: the appendix anchor states three indicators are used for the placebo "
            "studies and the following sentences define only minimum-wage, open-carry and abortion indicators, while the Penn World "
            "Table text invokes democracy and education indicators that are never defined."
        ),
        "verification_script": script3,
        "verification_stdout": out3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Regularization table caption misstates its designs; duplicate 'Random' rows and undefined Resample rows",
        "headline": "The regularization comparison table mixes in extra designs and reuses the same row label for two different experiments.",
        "impact_tier": "minor",
        "claim_ids": ["C3", "C4"],
        "direction": "weakens",
        "anchors": [
            anchor_from_line("Comparison of SC and DIFP estimators without regularization", "Table 6 caption"),
            anchor_from_line("Resample, $N = 200$", "Table 6, Resample N=200 row", kind="table"),
            anchor_from_line("Resample, $N = 400$", "Table 6, Resample N=400 row", kind="table"),
            anchor_from_line("| Random | 0.025 |", "Table 6, first Random row", kind="table"),
            anchor_from_line("| Random | 0.046 |", "Table 6, second Random row", kind="table"),
        ],
        "summary": (
            "Table 6 is captioned as covering the simulation designs of the CPS and Penn World Table results tables, but two of its "
            "rows (Resample with N=200 and N=400) appear in neither of those tables; they appear only in the later coverage table, "
            "whose caption says rows were artificially added and the treated share set to 10 percent, without saying how the added "
            "rows were generated. Table 6 also contains two rows both labelled simply 'Random' that refer to different experiments "
            "(the CPS wage design, synthetic-control error 0.025, and the Penn World Table GDP design, 0.046), distinguished only by "
            "their position in the table. The unregularized values in Table 6 do match Tables 2 and 3 row-for-row for the designs "
            "that correspond, so the numbers are not in doubt, but a reader following the caption cannot map every row to its "
            "experiment or reproduce the Resample designs from the text."
        ),
        "math_or_logic_trace": (
            "Verification script hardcodes Table 6 row labels in printed order and the Table 2/3 label set (with 'No Correlation' "
            "treated as Table 2's 'No Corr'). Set difference gives exactly ['Resample N=200', 'Resample N=400'], i.e. two Table 6 "
            "designs absent from Tables 2 and 3, contradicting the caption sentence anchored above. The script also counts two "
            "'Random' rows in Table 6 and prints their differing values (SC 0.025/DIFP 0.027 for the CPS design versus SC 0.046/"
            "DIFP 0.045 for the Penn World Table design, matching Tables 2 and 3 respectively), showing the label alone does not "
            "identify the experiment."
        ),
        "verification_script": script4,
        "verification_stdout": out4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked every RMSE/bias pair in Table 2 (14 designs x 5 methods) and Table 3 (3 designs x 5 methods): RMSE >= |bias| in all 85 cells, as required since RMSE^2 = bias^2 + variance.",
        "Checked that every bolded (best) RMSE in Tables 2 and 3 is in fact the row minimum (ties bolded in the No M and Only Noise rows): all correct.",
        "Cross-checked Table 6 unregularized SC and DIFP RMSEs against Tables 2 and 3 design-by-design: all matching rows agree to the printed three decimals (CPS Random and Penn World Table Random treated as the separate designs they are).",
        "Computed implied component variances F^2+M^2+noise^2 from Tables 2 and 3: baseline CPS 1.0037 and Penn World Table 1.0021, close to the stated unit variance; Hours (1.1148) and U-rate (1.1116) sum higher, but the paper does not state that the fitted AR(2) noise component must preserve the empirical residual variance, so this was triaged as not a ticketable flaw.",
        "Checked Penn World Table AR(2) coefficients (0.91, -0.22) for stationarity: phi1+phi2=0.69<1, phi2-phi1=-1.13<1, |phi2|<1, characteristic roots have modulus about 0.47 < 1.",
        "Verified Table 3 claims directly: SDID has the lowest RMSE in all three rows (0.031/0.030/0.037) and DID bias is 0.175 (democracy) and 0.162 (education) versus -0.006 under random assignment.",
        "Verified Table 2 baseline ranking: SDID RMSE 0.028 is the row minimum, ahead of DIFP 0.032, MC 0.035, SC 0.037 and DID 0.049.",
        "Counted Table 5 law prevalences (minimum wage 7/50, open carry 24/50, abortion 18/50; 50 distinct states) and compared them with the at-most-10 treated-unit cap described in the assignment footnote.",
        "Checked year-range arithmetic for both simulation studies (CPS 1979-2019, Penn World Table 1959-2007) against the stated T=40 and T=48, using the California 1970-2000 = 19+12 split as the inclusive-counting control.",
        "Read the assignment-model equations, the capping footnote, the Simulation Results and Penn World Table text, and the Placebo Study Details appendix for calibration details (indicator definitions, logistic specification, treated counts).",
        "Triaged the deterministic forensics summary (0 flags across all checks) and confirmed no replication code or data files are present in the workspace to rerun the 1000-replication simulations.",
        "Ran each ticket's standalone verification script (hardcoded Table 2/3/5/6 numbers, no local file reads) and captured its printed output into verification_stdout.",
    ],
}

out_path = ROOT / "analysis/pkt_84891b203636_submission.json"
out_path.write_text(json.dumps(submission, indent=2))
print(f"wrote {out_path} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:80], "| anchors:", len(t["anchors"]))
