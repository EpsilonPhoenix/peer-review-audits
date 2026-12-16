import json, subprocess, pathlib
root = pathlib.Path(".")
paper_lines = (root/"parsed/paper.md").read_text(encoding="utf-8").splitlines()

def line(n): # 1-based
    return paper_lines[n-1]

def substr_from_line(n, start):
    s=line(n)
    i=s.index(start)
    return s[i:]

def run_script(path):
    out=subprocess.check_output(["python3", path], text=True)
    return (root/path).read_text(encoding="utf-8"), out.strip()

s1, o1 = run_script("analysis/verify_smape_extreme.py")
s2, o2 = run_script("analysis/verify_uc3_specification.py")
s3, o3 = run_script("analysis/verify_r2_negative.py")

t1 = {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "SMAPE worst-case derivation misstates the zero cases",
    "headline": "The paper's list of worst-case SMAPE situations includes a perfect zero prediction and misses the real zero cases.",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": (
        "In Methods, the derivation of the worst SMAPE value substitutes the wrong zero condition and then summarises it incorrectly. "
        "For a prediction of 0 against an actual value of 5 the per-element ratio used in the derivation is 1, the maximum, and the same holds for prediction 3 against actual 0, but those one-zero cases are not what the summary lists. "
        "Instead the summary twice lists prediction 0 and actual 0 for every element as a worst case, even though that ratio is 0/0 and undefined, and even though the paper's own perfect-fit derivation says prediction equals actual is perfect. "
        "This is a localised mistake in the extreme-case explanation: the synthetic examples use non-zero actual values, so their computed SMAPE values are unaffected, but the stated characterisation of when SMAPE reaches its maximum is wrong."
    ),
    "anchors": [
        {
            "exact_quote": substr_from_line(423, "j0j"),
            "location": "Methods - SMAPE extreme cases (SMAPE = 2 derivation)",
            "source_kind": "text",
        },
        {
            "exact_quote": "Summarising, SMAPE reaches its worst value 200% if",
            "location": "Methods - SMAPE extreme cases (summary of worst case)",
            "source_kind": "text",
        },
        {
            "exact_quote": "Xi = 0 and Yi = 0 for all i = 1,...,m",
            "location": "Methods - SMAPE extreme cases (summary list, repeated twice)",
            "source_kind": "text",
        },
        {
            "exact_quote": "and thus Xi = Yi, that is, perfect regression.",
            "location": "Methods - SMAPE extreme cases (SMAPE = 0 derivation)",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": (
        "The paper reduces the worst case to |a-b|/(|a|+|b|)=1 for every element. "
        "With a=0 this equals |b|/|b|=1 when b is non-zero (script: n(0,5)=1.0), and with b=0 it is 1 when a is non-zero (n(3,0)=1.0). "
        "At a=b=0 the expression is 0/0 and undefined (script raises ZeroDivisionError), so it cannot be the stated worst case, and the condition 'if b = 0' in the a=0 sentence is reversed. "
        "Non-zero equal values give n(2,2)=0, and opposite signs give n(5,-5)=1, confirming the maximum condition apart from the mishandled/one-zero-omitted cases. "
        "The duplicated zero-zero bullet also conflicts with the paper's SMAPE=0 conclusion Xi=Yi, which 0=0 satisfies."
    ),
    "verification_script": s1,
    "verification_stdout": o1,
    "related_flag_ids": [],
}

t2 = {
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "UC3/Table 2 is underspecified: undisclosed noise and a non-unique '10th-degree' interpolant",
    "headline": "The UC3 example in Table 2 cannot be rebuilt because its added noise values and its polynomial are not actually specified.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": (
        "Use case UC3 defines the actual values by adding an unspecified noise term N(i) to the line y=x, but never gives those noise values, a distribution, or a seed. "
        "Table 2's exact numbers depend entirely on that missing noise: for the first two points the paper reports R2=-16.1555357 and cnSMAPE=0.3419595 for the correct model, whereas innocuous alternative noise choices in the verification script give (1.0, 1.0) with no noise and (-1.6530612, 0.7689394) with noise [-0.4,-0.7]. "
        "The wrong model is also misdefined: a degree-10 polynomial through only ten points is not unique (the unique interpolant through ten points has degree at most 9), because adding any multiple of the product of (x-i) for i=1..10 leaves the ten fitted points unchanged while changing the next prediction by multiples of 3,628,800. "
        "A reader therefore cannot recompute Table 2, including the headline wrong-model values at N=20 (R2=-4.583919 x 10^10, cnSMAPE=0.5000000), from the paper's description alone. "
        "This weakens the UC3 part of the evidence, even though the other synthetic examples checked out."
    ),
    "anchors": [
        {
            "exact_quote": "as the same points of T with a small amount of noise N",
            "location": "Results and Discussion - UC3 use case (definition of REAL with noise N(i))",
            "source_kind": "text",
        },
        {
            "exact_quote": "the 10-th degree polynomial exactly passing through the points ri for 1 ≤i ≤10.",
            "location": "Results and Discussion - UC3 use case (definition of the wrong model)",
            "source_kind": "text",
        },
        {
            "exact_quote": "| 20 | 0.9635534 | 0.8870441 | −4.583919 × 1010 | 0.5000000 |",
            "location": "Table 2 UC3 use case, N=20 row",
            "source_kind": "table",
        },
    ],
    "math_or_logic_trace": (
        "Correct-model metrics at N=2 are functions of the two undisclosed noise values: actuals are 1+N(1) and 2+N(2), predictions are 1 and 2. "
        "The script hardcodes Table 2's reported (-16.1555357, 0.3419595) and shows other admissible noise choices give (1.0, 1.0) and (-1.6530612, 0.7689394), so the reported pair cannot be obtained without the missing N(i) sequence. "
        "For the wrong model, let g(x)=product_{i=1}^{10}(x-i). Then g(i)=0 for i=1..10 and g(11)=10!=3628800 (script output). "
        "Hence interpolant + t*g is a degree-10 polynomial through the same ten points for every t, with arbitrary value at x=11; 'the 10-th degree polynomial' through ten points does not define a unique PREDw. "
        "The unique interpolant through ten points has degree at most 9, so the stated model and the missing noise together make Table 2 irreproducible from the text."
    ),
    "verification_script": s2,
    "verification_stdout": o2,
    "related_flag_ids": [],
}

t3 = {
    "violation_type": "math_derivation_error",
    "severity": "medium",
    "title": "R2<0 characterisation ignores prediction-set and test-set evaluation",
    "headline": "Negative R-squared values are not limited to constrained linear fits, contrary to the Methods description.",
    "impact_tier": "minor",
    "claim_ids": ["C2", "C3"],
    "direction": "weakens",
    "summary": (
        "Methods states that a negative R2 case is only possible with linear regression when the intercept or slope is constrained. "
        "That overlooks how the paper itself uses R2: as a score for arbitrary prediction sets in the synthetic use cases and for models evaluated on held-out test data. "
        "The paper's own UC4 prediction set (actual 1,1,1,1,1,2,3; predicted all 1s) gives R2=-0.3461538, and UC2 with the last ten predictions set to zero gives R2=-0.0955296, neither of which is described as a constrained linear-regression fit. "
        "The verification script also shows an unconstrained line y=x fitted exactly on training points (1,1),(2,2),(3,3) scoring R2=-3.0 on test actuals (3,2,1). "
        "The error is localised - the paper computes negative values correctly in its examples - but the stated condition for when R2 can be negative is false for the evaluation setting used throughout the paper."
    ),
    "anchors": [
        {
            "exact_quote": "This case is only possible with linear regression when either the intercept or the",
            "location": "Methods - R-squared, R2 < 0 case",
            "source_kind": "text",
        },
        {
            "exact_quote": "−0.346 and SMAPE = 0.238.",
            "location": "Results and Discussion - UC4 use case",
            "source_kind": "text",
        },
        {
            "exact_quote": "PREDstart, 0.6293 for PREDmiddle and −0.0955 for PREDend.",
            "location": "Results and Discussion - UC2 use case",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": (
        "R2 = 1 - SSE/SST is negative exactly when SSE exceeds SST, for any actual/predicted pairs submitted to the formula. "
        "Script recomputation from the paper's hardcoded UC4 values gives -0.34615384615384603, matching the reported -0.346, and from UC2-end (actual 1..100, last ten predictions 0) gives -0.09552955295529553, matching -0.0955; both prediction sets are defined directly in UC2/UC4, not as constrained linear-regression fits. "
        "A further hardcoded counterexample fits the unconstrained line y=x exactly on training data and evaluates it on test actuals (3,2,1) with predictions (1,2,3), giving R2=-3.0 with no constraint on intercept or slope. "
        "Thus negativity is not confined to constrained fits once R2 is used, as in this paper, on prediction sets and held-out data; at most the statement could describe a special in-sample fitted-model case, which the text does not state."
    ),
    "verification_script": s3,
    "verification_stdout": o3,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [t1, t2, t3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed UC1/Table 1 from the stated definition (actual 1..100, points 1,6,11,... set to 0) for j=5..20: all R2 and cnSMAPE values match Table 1 (e.g. j=20 gives R2=0.2359, cnSMAPE=0.8000).",
        "Recomputed UC2 from the stated prediction sets: start R2=0.9953795, middle R2=0.6293429, end R2=-0.0955296, cnSMAPE=0.9 in all three cases, matching the reported 0.995, 0.6293 and -0.0955.",
        "Recomputed UC4 (actual 1,1,1,1,1,2,3; predicted all 1s): R2=-0.3461538, SMAPE=0.2380952, cnSMAPE=0.8809524, matching the reported -0.346, 0.238 and 88.1%.",
        "Recomputed the UC5 example (actual 1,2,3,4,5; predicted 1,2,3,5,2): R2=0.0, SMAPE=0.2158730, cnSMAPE=0.8920635, matching the reported R2=0 and cnSMAPE=0.89.",
        "Recomputed the Methods R2=0 numerical example: mean of Y is 45.916176, MSE=1051.511079 and mean SST=1051.511197, giving R2 about 1.1e-7, consistent with the reported MSE=MST=1051.511 and R2 approximately 10^-8.",
        "Checked the SMAPE=0 and SMAPE=2 extreme-case derivations element by element, including zero, equal-value and opposite-sign cases; this produced the SMAPE worst-case ticket.",
        "Attempted to recompute UC3/Table 2 from the text: the noise sequence N(i) is nowhere given and the stated degree-10 interpolant through ten points is non-unique, producing the UC3 specification ticket; sensitivity examples are in its standalone script.",
        "Checked the R2<0 Methods paragraph against UC2/UC4 prediction sets and a hardcoded unconstrained-fit/test-set counterexample, producing the R2-negative ticket.",
        "Triaged the single forensics sample_drift flag (flg_614347e89879): dismissed as a false positive conflating the obesity dataset size of 2,111 individuals in the medical scenarios with the synthetic UC3 size N=20 in Table 2; no observations were dropped between those unrelated examples, so no ticket was opened for it.",
        "Ran each ticket's standalone verification script locally and captured its stdout for the submission (SMAPE zero cases, UC3 noise/degree sensitivity, and UC2/UC4 plus test-set R2 values).",
    ],
}

# sanity: headline/summary must not contain internal workspace paths
blob=json.dumps(submission, ensure_ascii=False)
assert "parsed/" not in blob and "forensics.json" not in blob
out=root/"analysis/pkt_dc82fb3c1bb9_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False)+"\n", encoding="utf-8")
print("wrote", out)
for t in submission["new_tickets"]:
    assert t["headline"] and t["impact_tier"] in {"critical","major","minor","clean"}
    # verify anchors present in paper text (normalized whitespace)
    paper_norm=" ".join((root/"parsed/paper.md").read_text(encoding="utf-8").split())
    for a in t["anchors"]:
        q=" ".join(a["exact_quote"].split())
        print(t["title"][:30], "anchor-in-paper:", q in paper_norm, repr(q[:60]))
