import json, subprocess, sys
from pathlib import Path

root = Path("/tmp/apr-swarm-work/paper_6192b15ec42c/data/papers/10_1162_rest_a_01414_6254a36111")
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(needle_start, needle_end_inclusive=None, location="Section 4"):
    i = paper.find(needle_start)
    assert i >= 0, needle_start
    if needle_end_inclusive is None:
        q = needle_start
    else:
        j = paper.find(needle_end_inclusive, i)
        assert j >= 0, needle_end_inclusive
        q = paper[i:j+len(needle_end_inclusive)]
    assert q in paper
    assert "\n" not in q, q
    return {"exact_quote": q, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

def run_script(name):
    p = root / "analysis" / name
    script = p.read_text(encoding="utf-8")
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True, cwd=str(root))
    return script, out.stdout.rstrip("\n")

script_a, stdout_a = run_script("verify_prop3_baseline_trend.py")
script_b, stdout_b = run_script("verify_prop3_binary_dose.py")
script_c, stdout_c = run_script("verify_prop1_placebo_range.py")

for s in (script_a, script_b, script_c):
    assert "open(" not in s and "parsed/" not in s and "paper.md" not in s

tickets = [
    {
        "violation_type": "math_derivation_error",
        "severity": "high",
        "title": "Proposition 3 needs common never-treated trends, not only the stated parallel-trends assumption",
        "headline": "The distributed-lag decomposition needs a stronger trend assumption than the paper states.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Proposition 3 is stated under Assumptions 1-2, but those assumptions only require a common status-quo trend "
            "among groups that start with the same baseline dose. Groups starting at different doses can have different "
            "never-treated trends, and a regression with only group and period effects cannot absorb that difference. "
            "In a six-group example satisfying the stated assumptions and a correctly specified distributed-lag model with "
            "a constant effect of 2, the distributed-lag coefficient is 0.461 instead of the decomposition's prediction of 2. "
            "The result needs an extra condition, such as everyone starting at zero or a common trend in the never-treated outcome."
        ),
        "anchors": [
            anchor("Proposition 3 (Application of Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a)",
                   None,
                   "Section 4.3, Proposition 3"),
            anchor("to Regression 3) If Regression 3 is well-defined, Assumptions 1-2 hold and for all g and",
                   None,
                   "Section 4.3, Proposition 3"),
            anchor("Assumption 2 requires that if two groups have the same period-one treatment, then they have",
                   None,
                   "Section 2, Assumption 2"),
        ],
        "math_or_logic_trace": (
            "The proof of the decomposition writes Y_{g,t}=Y_{g,t}(0^t)+sum_l gamma^l_{g,t}D_{g,t-l} and uses Regression 3's "
            "group and period fixed effects to absorb E[Y_{g,t}(0^t)|D]. That step is valid if the all-zero outcome has a "
            "group-plus-period form, or if every group has D_{g,1}=0 so the status quo in Assumption 2 is the all-zero outcome. "
            "Assumption 2 as stated imposes common trends only for groups with the same D_{g,1}, for the status-quo outcome "
            "that keeps that baseline dose. It does not equate all-zero trends across different baseline doses. "
            "Counterexample (K=0): D paths in the script have baseline-0 groups switching up at periods 3, 5, or never and "
            "baseline-1 groups switching down at periods 4, 5, or never. Let Y_{g,t}(d)=alpha_g+t*1{D_{g,1}=1}+2*d_t, "
            "alpha_g=0,10,...,50. No anticipation holds (only current d_t matters). Status-quo trends are 0 for every "
            "baseline-0 group and 1 for every baseline-1 group, so Assumption 2 holds. The linear model holds with "
            "gamma_{g,t}^0=2 for all cells and all binary (indeed all real) doses. Proposition 3 predicts the coefficient "
            "is a weighted average of gamma with weights summing to one, hence 2. OLS of Y on group effects, period effects "
            "and D gives 0.4611398964, because the term t*1{D_{g,1}=1} is neither group-plus-period nor spanned by the "
            "regressors and is correlated with the residualised treatment. Weight sum for the own lag is printed as 1.0, so "
            "the failure is the omitted baseline-specific trend term, not weight normalisation. Restricting to D_{g,1}=0 "
            "for all g, or assuming common all-zero trends (or baseline-dose-by-period effects), repairs the proposition; "
            "as printed the exact decomposition and its weight-sum claims do not follow from Assumptions 1-2."
        ),
        "verification_script": script_a,
        "verification_stdout": stdout_a,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Proposition 3's linearity assumption covers only binary dose vectors",
        "headline": "The distributed-lag result as written only covers yes/no treatments, not larger doses.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "Proposition 3 assumes a linear dose response only when every dose is 0 or 1. The paper then treats the result "
            "as applicable to non-binary treatments. A dose of 2 can have a nonlinear effect while still agreeing with "
            "linearity at doses 0 and 1, which breaks the stated decomposition. In the script's example the effect implied "
            "by doses 0 and 1 is 1, so the proposition predicts a coefficient of 1, but the actual coefficient is 1.956. "
            "The assumption should cover the dose values that actually occur."
        ),
        "anchors": [
            anchor("such that for all d ∈{0, 1}t, Yg,t(d) =",
                   None,
                   "Section 4.3, Proposition 3"),
            anchor("Corollary 1 in de Chaisemartin and D’Haultfœuille (2023a) was only proven for binary treatments, but extending it to non-binary treatments is straightforward.",
                   None,
                   "Section 4.3, interpretation of Proposition 3"),
        ],
        "math_or_logic_trace": (
            "Take K=0 so Proposition 3's model is Y_{g,t}(d)=Y_{g,t}(0)+gamma_{g,t}d_t. In the script D_{g,1}=0 for all "
            "groups (so baseline-trend issues are absent), Y_{g,t}=alpha_g+period effect+phi(D_{g,t}) with phi(d)=d^2, and "
            "actual doses are 0, 1 and 2. For every binary dose vector, phi(0)=0 and phi(1)=1, hence phi(d)=d and the "
            "Proposition 3 assumption holds with gamma_{g,t}=1. The proposition predicts a weighted average of gamma, "
            "i.e. 1. But at dose 2, phi(2)=4 whereas the linear model predicts gamma*2=2. OLS gives beta_dl,0=1.9555555556, "
            "not 1. Therefore the binary-only linearity assumption is insufficient for the non-binary extension claimed "
            "in the text; linearity must be assumed at the realised dose support. Under that strengthened assumption the "
            "algebra is correct, so this is a minor statement gap rather than a failure of the underlying weight argument."
        ),
        "verification_script": script_b,
        "verification_stdout": stdout_b,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Proposition 1 interpretation gives the wrong index range for placebo coefficients",
        "headline": "A placebo-testing remark for Proposition 1 names the wrong years.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "After Proposition 1, the text says the coefficients for l=1 to F-2 should have expectation zero. Those are "
            "post-treatment years, where a real effect should generally appear. The zero-expectation placebo coefficients "
            "are the pre-treatment ones, with negative l. In the script example, the first two post-treatment coefficients "
            "equal 1 while the pre-treatment coefficients equal 0. Proposition 1 itself states the correct negative range, "
            "so this affects only the interpretation sentence, not the proposition."
        ),
        "anchors": [
            anchor("Point 2 of Proposition 1 shows that for l∈{1, ..., F −2},",
                   None,
                   "Section 4.1, interpretation of Proposition 1"),
            anchor("For l∈{−F + 2, ..., −1}, researchers",
                   None,
                   "Section 4.1, Regression 1"),
            anchor("for all l∈{−F + 2, ..., −1}, E",
                   None,
                   "Section 4.1, Proposition 1 point 2"),
        ],
        "math_or_logic_trace": (
            "Regression 1 indexes coefficients by the regressor I_g*1{t=F-1+l} for l in {-F+2,...,T-F+1}, l!=0. The paper's "
            "own text identifies l in {-F+2,...,-1} as the placebo (pre-treatment) coefficients and Proposition 1 point 2 "
            "states E[beta_fe,l|D]=0 for exactly that negative range when F>2. The interpretation sentence instead claims "
            "zero for l in {1,...,F-2}, which are the first F-2 post-treatment periods. Counterexample: F=4, T=7, "
            "I=(0,1,3), delta_{g,l}=I_g for treated groups so delta_{g,l}/I_g=1. By Proposition 1 point 1 (weights sum to "
            "one) beta_fe,1=beta_fe,2=1, as the OLS script confirms, whereas beta_fe,-1=beta_fe,-2=0. The range in the "
            "interpretation sentence therefore has the wrong sign; it should be l in {-(F-2),...,-1}. The PDF page image "
            "was checked to confirm the positive range is printed in the paper and is not a text-extraction artefact."
        ),
        "verification_script": script_c,
        "verification_stdout": stdout_c,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recounted the Web Appendix Table 1 census of AER 2015-2019 highly cited TWFE papers row by row: 26 papers in total; 4 classified Binary, staggered; 2 classified Binary, no variation in timing; of the remaining 20, 9 marked Yes for estimating dynamic effects and 11 marked No. This matches the Section 4 text (26; four binary and staggered; two binary with no timing variation; four of those six estimate dynamic effects; 11 static-only and nine dynamic among the other 20).",
        "Verified Proposition 1 by OLS simulation over random treatment intensities and group effects (with zero effect for zero-intensity groups): Regression 1 coefficients matched the stated intensity-weighted formula for delta_{g,l}/I_g and pre-treatment placebo coefficients were zero to numerical precision (max abs deviation about 1e-13 in the corrected random check).",
        "Verified Proposition 2 point 1 by basis-coefficient tests in random binary-and-staggered (Design 1) panels: setting one normalised effect delta_{g,k}/Dbar_{g,k} to 1 and the rest to 0, the local-projection OLS coefficient reproduced the stated weight w^{lp,l}_{g,k} (1,681 basis cases, no mismatches).",
        "Searched 3,000 random Design 1 panels for counterexamples to Proposition 2 point 2 in the well-defined range: no case with all weights nonnegative for l>=2 and no case with weight sum >=1 for 2<=l<=min_g F_g within the well-defined range were found.",
        "Verified Proposition 2 point 3 in 200 random Design 3 panels: for l=1 the stated weights sum to 1 to numerical precision in every well-defined case.",
        "Verified that the Proposition 3 weight decomposition reproduces distributed-lag OLS coefficients to machine precision when linearity holds at all realised doses and the never-treated outcome is group-plus-period (random binary and non-binary simulations); the two Proposition 3 tickets isolate the two printed-assumption gaps (baseline-specific status-quo trends and binary-only dose linearity).",
        "Triaged forensics.json: it reports 0 flags, so there were no deterministic flags in this scope to confirm or dismiss; the tickets above come from independent analytical and numerical checks.",
        "Checked the PDF page image for the Proposition 1 interpretation sentence to confirm the positive index range {1,...,F-2} is printed in the paper rather than produced by text extraction.",
    ],
}

out = root / "analysis/pkt_65bbda162fec_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2), encoding="utf-8")
print("wrote", out)
for t in tickets:
    print(t["title"])
    print(t["verification_stdout"])
    print("---")
