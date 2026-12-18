import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_81f3c23458ee/data/papers/10_3386_w32117_da04e3420d")
script = (root/"analysis/standalone_thm32b.py").read_text(encoding="utf-8")
out = subprocess.run(["python3", str(root/"analysis/standalone_thm32b.py")], capture_output=True, text=True, check=True)
stdout = out.stdout.rstrip("\n")
assert "open(" not in script and "parsed/" not in script
# verify anchors are exact substrings of paper.md
paper = (root/"parsed/paper.md").read_text(encoding="utf-8")
anchors_spec = [
    ("+, and E[\u2206Y |D = d] is differentiable on Dc", "Section 3.2.1, Assumption 4(a)"),
    ("= ACRT(d|d) + \u2202ATT(d|l)", "Section 3.2.1, Theorem 3.2(b)"),
    ("we do not require Yt(d) to be differentiable (or even continuous), but rather", "Section 3.1, footnote on causal-response notation"),
    ("holds by using the arguments in Equations (A.3) and (A.4). The result holds by taking the limit as", "Appendix A.1, proof of Theorem 3.2"),
]
for q,_ in anchors_spec:
    assert q in paper, q
ticket = {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Theorem 3.2(b) needs the two marginal effects to exist separately, which Assumption 4(a) does not guarantee",
    "headline": "A continuous-dose decomposition can fail because the separate marginal effects it names may not exist, even when the observed slope does.",
    "impact_tier": "minor",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": (
        "Theorem 3.2(b) splits the slope of observed outcome changes with dose into two parts: a causal-response part "
        "and a selection-bias part. The paper's continuous-dose assumption only states that the observed conditional mean "
        "is differentiable, so only the combined slope is guaranteed to exist. The two parts need not exist separately. "
        "In the counterexample in the verification script, parallel trends holds, the observed mean equals the dose so its "
        "slope is 1 everywhere, yet the causal-response difference quotient equals 1 plus sin(1/h), which approaches 1 along "
        "one sequence of tiny dose increments and 2 along another, so that marginal effect has no limit and the right-hand "
        "side of Theorem 3.2(b) is undefined. Adding an assumption that the average effect function is differentiable in both "
        "the dose and the dose-group arguments (equivalently, that both marginal-effect limits exist) fixes the statement. "
        "This does not affect the paper's main identification conclusions: the discrete-dose selection-bias decomposition, "
        "Theorem 3.1, and the strong-parallel-trends results in Theorem 3.3 all hold without this extra smoothness."
    ),
    "anchors": [
        {"exact_quote": q, "location": loc, "source_kind": "text"} for q, loc in anchors_spec
    ],
    "math_or_logic_trace": (
        "Let doses lie in (0,2), set the untreated trend to 0 for every group (so PT holds), and define the mean potential "
        "outcome for group g at dose l by mu(l|g)=l+(l-g)sin(1/(l-g)) for l!=g and mu(g|g)=g. Then the observed mean "
        "m(d)=E[delta Y|D=d]=mu(d|d)=d is differentiable with m'(d)=1, satisfying Assumption 4(a)'s differentiability "
        "requirement on E[delta Y|D=d]. With ATT(l|g)=mu(l|g)-mu(0|g), the right-hand difference quotient defining "
        "ACRT(d|d) is [ATT(d+h|d)-ATT(d|d)]/h = 1+sin(1/h) for h>0 (the mu(0|d) and diagonal terms cancel). Taking "
        "h_k=1/(2 pi k) gives quotient 1 for all k, while h_k'=1/(2 pi k+pi/2) gives quotient 2 for all k; both sequences "
        "tend to 0, so the limit defining ACRT(d|d) does not exist. Hence the decomposition in Theorem 3.2(b), "
        "m'(d)=ACRT(d|d)+selection-bias derivative, has an undefined right-hand side under Assumptions 1-4(a) and PT alone, "
        "even though m'(d)=1. The appendix proof obtains part (b) by taking h->0 in a sum of two difference quotients, which "
        "requires each quotient to converge separately; Assumption 4(a) only gives convergence of their sum (the total "
        "derivative of ATT(d|d)=m(d)-constant). The needed extra regularity is joint differentiability of ATT(l|d') in (l,d') "
        "at the diagonal, or direct assumption that both marginal limits exist. Theorem 3.3(c) is unaffected because under SPT "
        "ACRT(d) is the derivative of ATT(d)=m(d)-constant, which Assumption 4(a) does guarantee."
    ),
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": [],
}
submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Re-derived Theorem 3.1 (ATT(d|d) and ATTloc under PT) from Assumptions 1-4 and PT and verified it in a numeric two-period example: for doses 1, 2, 4 the identity ATT(d|d)=E[delta Y|D=d]-E[delta Y|D=0] held exactly, as did ATTloc=3.25 under treated-dose weights 0.5/0.25/0.25.",
        "Verified Theorem 3.2(a) and 3.2(c) in the same numeric example: the dose-4 vs dose-2 outcome-change difference 3 split into causal effect 2 plus selection bias 1, and scaled by the dose gap into ACRT(4|4)=1.0 plus scaled selection bias 0.5 equals 1.5; changing only the unobserved counterfactual ATT(2|4) changed ACRT(4|4) from 1.0 to 2.5 with all observed means unchanged, confirming non-identification under PT alone.",
        "Verified Theorem 3.3(a),(b),(d) and Corollary 3.1(a),(c) in a numeric strong-parallel-trends example where ATT(1)=2, ATT(2)=5, ATT(4)=9 (ATTglob=4.5 and ACRTglob=2.25 under the same treated weights), and verified Corollary 3.1(b)'s continuous integral formula by numerical integration (value 1.5740 for the test density).",
        "Checked that the SPT-at-zero step in the Theorem 3.3 proof is load-bearing and correctly included: when SPT holds for positive doses but fails at dose 0, the Theorem 3.3(a) right-hand side was 4 while ATT was 2, matching the proof's use of SPT for all doses in the support including 0.",
        "Checked the sign and form of the continuous derivative decomposition in a smooth example at doses 0.3, 1.0 and 1.7: combined slope minus (causal response plus group partial) was zero to within 5e-16.",
        "Checked Assumption 4(a) against Theorem 3.2(b) with a constructed counterexample satisfying PT and differentiability of the observed conditional mean (slope 1) while the causal-response difference quotient 1+sin(1/h) has limits 1 and 2 along two sequences h->0+, so the separate marginal derivative in Theorem 3.2(b) does not exist; details and a standalone script are in the ticket.",
        "Read the Appendix A.1 proofs of Theorems 3.1-3.3 and Corollary 3.1 line by line and checked each equality step, including the aggregated-parallel-trends content of SPT at dose 0, the equivalence under PT between SPT and ATT(d|d)=ATT(d) for all d, and the discrete-dose formulas using the lowest treated dose relative to zero.",
        "Reviewed the deterministic forensics flags (none reported) and confirmed there are no replication files to audit in this scope; all theorems in scope are analytic, so verification was by re-derivation and numeric/symbolic examples rather than table recomputation."
    ],
}
path = root/"analysis/pkt_978a9a52cbbd_submission.json"
path.write_text(json.dumps(submission, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
print("wrote", path)
print("stdout lines:", len(stdout.splitlines()))
