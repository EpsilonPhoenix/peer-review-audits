import json, subprocess, sys, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_4a9df601223a/data/papers/10_1186_s12864_019_6413_7_4ee73c6a45")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(quote, location):
    assert quote in paper, f"Anchor not found: {quote[:80]!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text"}

def run_stdout(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

SCRIPT_RANGE = """import math
TP, FN, FP, TN = 1, 1, 0, 498
f1 = 2 * TP / (2 * TP + FP + FN)
mcc = (TP * TN - FP * FN) / math.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
print(f"TP={TP} FN={FN} FP={FP} TN={TN}")
print(f"F1={f1:.6f}")
print(f"MCC={mcc:.6f}")
print(f"MCC minus claimed upper bound F1 = {mcc - f1:.6f}")
print(f"F1 minus claimed lower bound MCC = {f1 - mcc:.6f}")
print("Both differences show the stated MCC/F1 ranges are violated")
"""

SCRIPT_EPSILON = """import math
for a, b in [(90, 10), (10, 90), (50, 50)]:
    correct = math.sqrt(2 * a * b * (a + b))
    if a > b:
        paper_denominator = f"{math.sqrt(2 * a * b * (a - b)):.6f}"
    elif a < b:
        paper_denominator = "undefined (negative number under square root)"
    else:
        paper_denominator = "undefined (division by zero)"
    print(f"a={a} b={b} correct_denominator={correct:.6f} paper_denominator={paper_denominator}")
for eps in [0.1, 0.01, 0.001]:
    a, b = 10, 90
    value = (a * eps - b * eps) / math.sqrt((a + b) * (a + eps) * (b + eps) * (2 * eps))
    print(f"a=10 b=90 epsilon={eps} exact_expression={value:.6f}")
print("The exact expression tends to 0, but the printed approximation is wrong or undefined")
"""

SCRIPT_SINGLE = """import math
N = 500
for eps in [0.1, 0.01, 0.001]:
    tp, fn, fp, tn = N, eps, eps, eps
    value_tp_only = (tp * tn - fp * fn) / math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    tp, fn, fp, tn = eps, N, eps, eps
    value_fn_only = (tp * tn - fp * fn) / math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    print(f"epsilon={eps} TP-only={value_tp_only:.6f} FN-only={value_fn_only:.6f}")
print("Limits are +0.500000 and -0.500000, not +1 and -1")
actual_labels = [1] * N
mean_actual = sum(actual_labels) / N
variance_actual = sum((x - mean_actual) ** 2 for x in actual_labels) / N
print(f"TP-only actual-label variance={variance_actual:.6f} (Pearson correlation undefined)")
"""

SCRIPT_COIN = """from math import comb
def exact_expected_f1(n_plus, n_minus):
    total = 0.0
    for tp in range(n_plus + 1):
        fn = n_plus - tp
        prob_tp = comb(n_plus, tp) * (0.5 ** n_plus)
        for tn in range(n_minus + 1):
            fp = n_minus - tn
            prob_tn = comb(n_minus, tn) * (0.5 ** n_minus)
            if tp == 0 and fp == 0 and fn == 0:
                f1 = 1.0
            else:
                f1 = 2 * tp / (2 * tp + fp + fn)
            total += prob_tp * prob_tn * f1
    return total
for n_plus, n_minus in [(10, 10), (50, 50)]:
    exact = exact_expected_f1(n_plus, n_minus)
    claimed = 2 * n_plus / (3 * n_plus + n_minus)
    print(f"n+={n_plus} n-={n_minus} exact_E[F1]={exact:.6f} claimed={claimed:.6f} difference={exact - claimed:.6f}")
print("Averaging the counts first and then taking the ratio is not the expected value of the ratio")
"""

SCRIPT_ONLY = """import math
TP, FN, FP, TN = 49, 51, 0, 100
tpr = TP / (TP + FN)
tnr = TN / (TN + FP)
mcc = (TP * TN - FP * FN) / math.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
print(f"Case1 TP={TP} FN={FN} FP={FP} TN={TN} TPR={tpr:.6f} TNR={tnr:.6f} MCC={mcc:.6f}")
TP, FN, FP, TN = 90, 10, 10, 90
tpr = TP / (TP + FN)
tnr = TN / (TN + FP)
mcc = (TP * TN - FP * FN) / math.sqrt((TP + FP) * (TP + FN) * (TN + FP) * (TN + FN))
balanced_accuracy = (tpr + tnr) / 2
gmean = math.sqrt(tpr * tnr)
print(f"Case2 TP={TP} FN={FN} FP={FP} TN={TN} TPR={tpr:.6f} TNR={tnr:.6f} MCC={mcc:.6f} BalancedAccuracy={balanced_accuracy:.6f} Gmean={gmean:.6f}")
print("Balanced accuracy above 0.9 forces both rates above 0.8, so MCC is not the only rate with that property")
"""

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Stated MCC-F1 ranges are violated by a valid confusion matrix",
        "headline": "The stated limits linking MCC and F1 scores are wrong for some valid score tables",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": "In the discussion of Figure 1 the paper says that for a given F1 value phi, MCC lies approximately between phi-1 and phi (width 1), and that for a given positive MCC value mu, F1 lies between mu and 1 (width 1-|mu|). Those bounds are false as general statements. For TP=1, FN=1, FP=0, TN=498 (500 samples in total), F1 is 0.666667 but MCC is 0.706398, which is above the claimed upper bound for MCC and above the claimed lower bound for F1 at that MCC value. The Table 3 Pearson correlations themselves reproduce exactly, so this flaw concerns the stated range interpretation, not the correlation numbers.",
        "anchors": [
            anchor(
                "In fact, for any value F1=ϕ, the MCC varies approximately between [ϕ−1,ϕ], so that the width of the variability range is 1, independent from the value of ϕ. On the other hand, for a given value MCC=μ, the F1 score can range in [0,μ+1] if μ≤0 and in [μ,1] if μ>0, so that the width of the range is 1−|μ|, that is, it depends on the MCC value μ.",
                "Relationship between measures section, discussion following Figure 1",
            )
        ],
        "math_or_logic_trace": "With TP=1, FN=1, FP=0, TN=498: F1 = 2*1/(2*1+0+1) = 0.666667. MCC = (1*498-0*1)/sqrt((1+0)*(1+1)*(498+0)*(498+1)) = 498/sqrt(497004) = 0.706398. The paper's first claim requires MCC <= F1 = 0.666667, violated by 0.039731. Its second claim for mu=MCC>0 requires F1 >= mu = 0.706398, violated by -0.039731. Hence neither the intervals nor the width formulas 1 and 1-|mu| hold in general.",
        "verification_script": SCRIPT_RANGE,
        "verification_stdout": run_stdout(SCRIPT_RANGE),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Epsilon-limit derivation for undefined MCC contains a wrong algebra step",
        "headline": "The shortcut used to fill in undefined MCC values has a wrong algebra step",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "To define MCC when a whole row or column is zero, the paper substitutes a small epsilon for the zero entries and prints an approximation whose denominator contains sqrt(2ab(a-b)). That step is wrong: the preceding exact expression has denominator factor sqrt(2(a+b)(a+epsilon)(b+epsilon)), which tends to sqrt(2ab(a+b)), not sqrt(2ab(a-b)). For a<b the printed denominator is not real, and for a=b it gives a division by zero, even though the exact epsilon expression itself tends to 0. So the conclusion MCC=0 for the trivial majority classifier survives, but the printed derivation does not establish it for many of the cases it claims to cover.",
        "anchors": [
            anchor(
                "MCC=aε−bε(a+b)(a+ε)(b+ε)(ε+ε)=εεa−b2(a+b)(a+ε)(b+ε)≈εa−b2ab(a−b)→0forε→0",
                "Notation and mathematical foundations, Matthews correlation coefficient subsection, Equation 3",
            ),
            anchor(
                "With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.",
                "Notation and mathematical foundations, Matthews correlation coefficient subsection",
            ),
        ],
        "math_or_logic_trace": "Exact substituted expression: (a*eps-b*eps)/sqrt((a+b)(a+eps)(b+eps)(2*eps)) = sqrt(eps)*(a-b)/sqrt(2(a+b)(a+eps)(b+eps)). As eps->0 the denominator factor tends to sqrt(2ab(a+b)). The paper instead prints sqrt(2ab(a-b)): for a=90,b=10 this is 379.473319 instead of the correct 424.264069; for a=10,b=90 it is the square root of a negative number; for a=b=50 it is zero in the denominator of the approximation (0/0 form), while the exact expression is identically 0. Direct evaluation at a=10,b=90 gives 0.059300, -0.005963... wait sign: values at eps=0.1,0.01,0.001 are -0.059300, -0.018846, -0.005963 tending to 0, confirming the limit but not the printed approximation.",
        "verification_script": SCRIPT_EPSILON,
        "verification_stdout": run_stdout(SCRIPT_EPSILON),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Perfect MCC values assigned to one-entry matrices where MCC is undefined",
        "headline": "Perfect MCC scores are assigned where the score is actually undefined",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The paper assigns MCC=+1 when a confusion matrix has only TP (or only TN) nonzero and MCC=-1 when it has only FP (or only FN) nonzero, and then says MCC is defined for all confusion matrices. Those one-entry matrices contain samples from only one actual class, so the Pearson correlation behind MCC has zero variance and is undefined. The assigned perfect scores are also not what the paper's own epsilon substitution gives: filling the three zero entries with a small epsilon tends to +0.5 (TP-only) or -0.5 (FN-only), not +1 or -1. These degenerate cases are outside the paper's two-class setup and have negligible effect on Table 3, but presenting MCC=+1 for a single-class dataset predicted trivially is misleading.",
        "anchors": [
            anchor(
                "If M has only one non-zero entry, this means that all samples in the dataset belong to one class, and they are either all correctly (for TP≠0 or TN≠0) or incorrectly (for FP≠0 or FN≠0) classified. In this situations, MCC=1 for the former case and MCC=−1 for the latter case.",
                "Notation and mathematical foundations, Matthews correlation coefficient subsection",
            ),
            anchor(
                "With these positions MCC is now defined for all confusion matrices M. As a consequences, MCC=0 for the trivial majority classifier, and 0 is also the expected value for the coin tossing classifier.",
                "Notation and mathematical foundations, Matthews correlation coefficient subsection",
            ),
        ],
        "math_or_logic_trace": "Take N=500 and a TP-only matrix with the other three entries replaced by eps: MCC(eps) = (500*eps-eps*eps)/sqrt((500+eps)(500+eps)(2*eps)(2*eps)) -> 0.5 as eps->0 (numerically 0.499800 at eps=0.1, 0.499980 at eps=0.01, 0.499998 at eps=0.001). An FN-only matrix similarly tends to -0.5. Neither limit equals the assigned +1/-1. Independently, a one-entry matrix has only one actual class present, so the actual-label variance is 0 and the Pearson correlation defining MCC is a 0/0 form, i.e. undefined rather than perfect.",
        "verification_script": SCRIPT_SINGLE,
        "verification_stdout": run_stdout(SCRIPT_SINGLE),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Coin-tossing F1 expectation confuses the ratio of averages with the average ratio",
        "headline": "The random-guessing F1 value is worked out incorrectly",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The paper states the expected F1 score of a coin-tossing classifier (each label chosen positive or negative with probability one half) as 2n+/(3n+ + n-). That number is obtained by inserting the expected counts into the F1 formula, but the expectation of a ratio is not the ratio of the expectations because F1 is nonlinear in the counts. Exact enumeration of the binomial distribution of TP and TN gives, for balanced n+=n-=10, an expected F1 of 0.493509 rather than the claimed 0.500000, and for n+=n-=50, 0.498741 rather than 0.500000. The error is small for large samples but the formula is presented as the exact expected value. Accuracy and MCC expectations for coin tossing (0.5 and 0) are not affected.",
        "anchors": [
            anchor(
                "the coin tossing classifier: this classifier randomly attributes to each sample, the label positive or negative with probability",
                "Notation and mathematical foundations, Accuracy subsection, coin tossing classifier paragraph",
            ),
            anchor(
                "Further, for the coin tossing algorithm, the expected value is",
                "Notation and mathematical foundations, F1 score subsection",
            ),
            anchor(
                "F1=2n+3n++n−.",
                "Notation and mathematical foundations, F1 score subsection, coin tossing formula",
            ),
        ],
        "math_or_logic_trace": "For a coin toss, TP~Binomial(n+,1/2) and TN~Binomial(n-,1/2) independently, with FN=n+-TP and FP=n--TN. The expected counts are TP=n+/2, FN=n+/2, FP=n-/2, and plugging these into 2TP/(2TP+FP+FN) gives 2n+/(3n+ + n-). But E[2TP/(2TP+FP+FN)] need not equal that plug-in value. Summing F1 weighted by the binomial probabilities (using the paper's own convention F1=1 when TP=FP=FN=0) gives E[F1]=0.493509 for n+=n-=10 (claimed 0.500000, difference -0.006491) and 0.498741 for n+=n-=50 (claimed 0.500000, difference -0.001259).",
        "verification_script": SCRIPT_COIN,
        "verification_stdout": run_stdout(SCRIPT_COIN),
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "medium",
        "title": "Claim that MCC is the only rate requiring majority success in both classes is false",
        "headline": "MCC is not the only score that needs success in both classes to be high",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The paper states that MCC is the only binary classification rate that generates a high score only if the predictor correctly predicts the majority of both positive and negative instances. As written, without any threshold, that uniqueness and majority wording fails twice over. First, MCC itself can be moderately high while the positive majority is missed: TP=49, FN=51, FP=0, TN=100 gives a true positive rate of 0.49 (minority, not majority) and MCC=0.569652. Second, other standard rates listed in the paper itself, balanced accuracy and the geometric mean, share the stated property at a high threshold: a balanced accuracy above 0.9 forces both class rates above 0.8, since each rate is at most 1. So MCC is not the only rate with this behaviour, even though near-perfect MCC does require success in both classes.",
        "anchors": [
            anchor(
                "MCC is the only binary classification rate that generates a high score only if the binary predictor was able to correctly predict the majority of positive data instances and the majority of negative data instances [80, 97].",
                "Notation and mathematical foundations, Matthews correlation coefficient subsection",
            ),
            anchor(
                "geometric mean (Gmean or G-mean) [82], and balanced accuracy [83], which all represent classwise weighted accuracy rates.",
                "Background section, Alternative metrics paragraph",
            ),
        ],
        "math_or_logic_trace": "Case 1: TP=49,FN=51,FP=0,TN=100 gives TPR=49/100=0.49 (<0.5, so positives are not mostly correct) and TNR=100/100=1, yet MCC=(49*100-0)/sqrt(49*100*100*151)=0.569652, a moderately high value comparable to the top MCC values the paper later treats as good. Hence a positive high-ish MCC does not strictly require a majority in both classes. Case 2 (uniqueness): with TPR=TNR=0.9, balanced accuracy=(0.9+0.9)/2=0.9 and G-mean=sqrt(0.9*0.9)=0.9, and any balanced accuracy >0.9 implies TPR>0.8 and TNR>0.8 because TPR,TNR<=1. Balanced accuracy and G-mean therefore also generate a high score only when both classes are mostly correct, contradicting 'only'.",
        "verification_script": SCRIPT_ONLY,
        "verification_stdout": run_stdout(SCRIPT_ONLY),
        "related_flag_ids": [],
    },
]

# Fix a wording slip in ticket 2 trace before writing (keep trace accurate)
tickets[1]["math_or_logic_trace"] = (
    "Exact substituted expression: (a*eps-b*eps)/sqrt((a+b)(a+eps)(b+eps)(2*eps)) "
    "= sqrt(eps)*(a-b)/sqrt(2(a+b)(a+eps)(b+eps)). As eps->0 the denominator factor tends to "
    "sqrt(2ab(a+b)). The paper instead prints sqrt(2ab(a-b)): for a=90,b=10 this is 379.473319 "
    "instead of the correct 424.264069; for a=10,b=90 it is the square root of a negative number; "
    "for a=b=50 it is zero, making the printed approximation a 0/0 form, while the exact expression "
    "is identically 0. Direct evaluation at a=10,b=90 gives -0.059300, -0.018846, -0.005963 at "
    "eps=0.1,0.01,0.001 tending to 0, confirming the limit but not the printed approximation."
)

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": "Parts of the assigned scope verified clean and are not ticketed: Table 3 Pearson correlations reproduce exactly by exhaustive enumeration under the paper's stated undefined-value conventions for N=10 through 500 (including 21,084,251 matrices at N=500); the TP=TN subset count of 63,001 matrices at N=500 and its PCC of 0.9542254 also reproduce; Table 1 layout and Table 2 classwise formulas are correct; MCC class-swap invariance, F1 asymmetry and TN-independence, trivial-majority accuracy equal to the no-information rate, accuracy expectation 0.5 and MCC expectation 0 for coin tossing all check out. The tickets above are localized to the Figure 1 range statements, the undefined-MCC derivation and conventions, the coin-toss F1 expectation, and an overstated uniqueness claim.",
    "checks_performed": [
        "Recomputed Table 3 MCC/accuracy/F1 Pearson correlations by exhaustive enumeration of all C(N+3,3) confusion matrices for N=10, 25, 50, 100, 200, 300, 400, 500 under the paper's conventions (MCC=0 for two-entry zero row/column cases, MCC=+1/-1 for one-entry cases, F1=1 when TP=FP=FN=0); all published values matched to six decimal places, confirming Table 3 numerically.",
        "Verified the N=500 enumeration count C(503,3)=21,084,251 stated for Figure 1, and the TP=TN subset claim: 63,001 matrices at N=500 with PCC(MCC,F1)=0.9542254, matching the text.",
        "Checked Table 1 confusion-matrix layout and every Table 2 formula (sensitivity/recall, specificity, precision/PPV, NPV, false positive rate, false discovery rate) against TP/FN/FP/TN definitions; all correct.",
        "Verified algebraically that MCC is invariant to swapping positive and negative labels, that F1 changes under swapping because it drops TN, and that F1 is independent of TN by its formula.",
        "Verified the trivial majority classifier: accuracy=max(n+,n-)/(n++n-) on imbalanced data, and that the exact epsilon expression (before the paper's faulty approximation step) tends to MCC=0 for two-entry column-zero matrices.",
        "Enumerated the coin-toss distribution exactly (TP and TN binomial with p=1/2) for several class sizes: expected accuracy 0.5 and expected MCC 0 confirmed; expected F1 differs from the paper's plug-in formula (ticketed).",
        "Searched and tested the Figure 1 range claims (MCC width 1 at fixed F1; F1 width 1-|MCC| at fixed MCC) with explicit confusion matrices; found a valid 500-sample matrix violating both bounds (ticketed).",
        "Tested the 'high MCC only if majority in both classes' and 'only rate' statements with explicit confusion matrices and with balanced accuracy / geometric mean thresholds (ticketed).",
        "Tested the epsilon-substitution limits for one-entry matrices and confirmed they tend to +/-0.5 rather than the paper's assigned +/-1 (ticketed).",
    ],
}

out = root / "analysis/pkt_bdcff1c247fa_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out} with {len(tickets)} tickets")
for t in tickets:
    print("---", t["title"])
    print(t["verification_stdout"], end="")
