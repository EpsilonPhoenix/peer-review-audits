import json, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_81f3c23458ee/data/papers/10_3386_w32117_da04e3420d")
script = (root / "analysis/standalone_negative_weights.py").read_text()
stdout = (root / "analysis/standalone_negative_weights_stdout.txt").read_text()

ticket = {
    "violation_type": "math_derivation_error",
    "severity": "low",
    "title": "Scaled-level weights need not be negative when every treated dose exceeds the overall mean dose",
    "summary": (
        "The paper presents the scaled-by-dose decomposition as one that displays negative weights "
        "while its weights still add up to one. That blanket statement needs an extra condition: some "
        "treated doses must lie below the overall mean dose. In an allowed case where 90 percent of "
        "units are untreated and treated doses lie between 10 and 11, the overall mean dose is only "
        "1.05, so every treated dose is above the mean. The scaled weight for a treated dose is then "
        "positive, the weight at dose zero is zero, and the weights sum to one, so this decomposition "
        "is a positive weighted average in that case. The decomposition formulas and their zero and "
        "one totals are correct; only the universal negative-weight interpretation is missing the "
        "support condition, so the main formulas and the Medicare application are not overturned."
    ),
    "headline": "A blanket warning about negative weights misses a case where every treated weight is positive",
    "impact_tier": "minor",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "their dose, also displays negative weights, though their weights integrate up to one and not zero.",
            "location": "Introduction, discussion of the TWFE decompositions in Theorem 3.4",
            "source_kind": "text",
        },
        {
            "exact_quote": "includes negative weights under the same conditions as in part (b), though the weights integrate",
            "location": "Section 3.3, discussion of Theorem 3.4 part (c) on scaled levels",
            "source_kind": "text",
        },
        {
            "exact_quote": "where ws(l) ≶0 for l ≶E[D], and",
            "location": "Section 3.3, Theorem 3.4 part (c)",
            "source_kind": "text",
        },
        {
            "exact_quote": "Assumption 4(a) allows for the smallest value of the treatment to be arbitrarily close to zero or",
            "location": "Section 3.2, discussion of Assumption 4(a) on treatment support",
            "source_kind": "text",
        },
        {
            "exact_quote": "strictly larger than zero, both of which are common in applications.",
            "location": "Section 3.2, discussion of Assumption 4(a) on treatment support",
            "source_kind": "text",
        },
    ],
    "math_or_logic_trace": (
        "Take a dose distribution satisfying Assumptions 2 and 4(a): P(D=0)=0.9 and D given D>0 is "
        "uniform on (10,11), so the treated density is positive throughout (dL,dU)=(10,11) and the "
        "smallest treated dose is strictly above zero, which the paper explicitly allows. The overall "
        "mean is E[D]=0.1*10.5=1.05, which is below dL=10, and Var(D)=0.1*(331/3)-1.05^2=9.930833. "
        "For every treated dose l in (10,11), l>0, l-E[D]>0 and f_D(l)=0.1>0, so the Table 1 scaled-level "
        "weight ws(l)=l(l-E[D])f_D(l)/Var(D) is strictly positive; its smallest limiting value at l=10 "
        "is 0.901234. At l=0 the factor l makes ws(0)=0. Hence there are no negative scaled-level "
        "weights at all, while the integral of ws over treated doses is E[D(D-E[D])]/Var(D)=1, so the "
        "scaled decomposition is a convex (positive, summing-to-one) weighted average of ATT(l|l)/l in "
        "this case. The same support point applies to the levels discussion: treated levels weights "
        "(l-E[D])f_D(l)/Var(D) are all positive here and integrate over treated doses to "
        "E[D]P(D=0)/Var(D)=0.095158, exactly offset by the zero-dose weight wlev0=-0.095158 attached to "
        "ATT(0|0)=0, so a negative weight on a treated level effect does not arise. Negative treated "
        "weights in parts (b) and (c) therefore require the missing condition that the treated support "
        "extends below E[D] with positive density (dL<E[D] with mass below the mean), not merely the "
        "sign rule ws(l) has the sign of l-E[D] where the density is positive. This is localized: the "
        "four decomposition identities in Theorem 3.4 and Table 1, their combined zero/one integrals, "
        "and the causal-response weights were re-derived and numerically verified, and the levels "
        "decomposition still is not a summing-to-one average in this case (its treated weights total "
        "0.095158)."
    ),
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Re-derived all four Theorem 3.4 / Table 1 decompositions from beta_twfe=Cov(D,change in Y)/Var(D) and numerically reconstructed beta_twfe in a distribution with P(D=0)=0.5 and treated doses uniform on [1,2] for three outcome-change functions (dose squared, exponential, and 1+2dose+0.3dose-squared): the causal-response, levels, scaled-levels, and scaled 2x2 reconstructions each matched beta_twfe to numerical precision.",
        "Verified the combined weight integrals in that example: levels treated integral 0.620690 plus zero-dose weight -0.620690 equals 0; scaled-levels integral equals 1; causal-response integral 0.379310 plus jump weight 0.620690 equals 1; scaled 2x2 double integral 0.034483 plus zero-dose integral 0.965517 equals 1, confirming the formulas in Table 1 as combined decompositions.",
        "Checked the sign rules in Theorem 3.4(b)-(c) against Table 1: levels and scaled-levels weights have the sign of dose minus mean dose wherever the dose density is positive, and causal-response and scaled 2x2 weights are nonnegative on the treated support.",
        "Checked the sensitivity claim logic for dropping the untreated group: removing untreated units changes the mean and variance of dose and therefore changes the causal-response weights, while dose-group causal responses among treated units are unchanged; the reported 78 percent shrink cannot be recomputed from the workspace because no replication data or code are included and no treated-only coefficient is reported elsewhere in the paper to cross-check (0.22 times the reported full-sample 1.14 implies about 0.25).",
        "Checked internal arithmetic around the decomposition discussion: the weighted binary representation's reported numerator 0.60 divided by denominator 0.53 is about 1.13, consistent with the reported TWFE coefficient 1.14 after rounding, and rescaling dose from a 0-1 to a 0-100 scale correctly divides beta_twfe by 100 while leaving a treated-versus-untreated average unchanged.",
        "Tested edge cases for the negative-weight statements: constructed a distribution allowed by Assumption 4(a) (90 percent untreated, treated doses uniform on (10,11), overall mean dose 1.05 below the smallest treated dose) in which every treated scaled-level and levels weight is positive, with a standalone exact-fraction script; this is the basis of the minor ticket.",
        "Reviewed forensics.json (no flags) and confirmed no replication files are present, so Table 1 arithmetic was audited by independent re-derivation and numerical integration rather than by re-running author code.",
    ],
}

out = root / "analysis/pkt_62f53091a161_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print(out)
print("stdout chars", len(stdout))
