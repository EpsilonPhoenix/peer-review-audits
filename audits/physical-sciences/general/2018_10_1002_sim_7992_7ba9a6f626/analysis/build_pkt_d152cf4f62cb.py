import json, subprocess, pathlib

root = pathlib.Path('/tmp/apr-swarm-work/paper_78a2e557ae94/data/papers/10_1002_sim_7992_7ba9a6f626')
script = (root / 'analysis/eq13_check.py').read_text(encoding='utf-8')
stdout = subprocess.run(['python3', str(root / 'analysis/eq13_check.py')], capture_output=True, text=True, check=True).stdout

ticket = {
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Equation (13) has the wrong sign for survival models",
    "headline": "The formula for working out survival-model performance from event counts has a plus sign where a minus belongs.",
    "impact_tier": "major",
    "claim_ids": ["C1", "C3"],
    "direction": "weakens",
    "summary": "Section 3.1 gives a formula for working out the no-predictor (null) log-likelihood for an exponential survival model from the number of events (E) and total follow-up time (T). The formula adds the event term instead of subtracting it: it should be E times ln(E/T) minus E, not plus E. Using the numbers in the paper's survival illustration (161 events in 2483 person-years among 1200 participants), the printed formula gives -279.47 and a maximum Cox-Snell R-squared of 0.37, whereas the correct formula gives -601.47 and 0.63. That maximum is used directly in Equation (26) for the second sample-size criterion, so survival studies following the printed formula can get the wrong required shrinkage and sample size. Binary-outcome models, which use the separate Equation (12), are not affected, and the main shrinkage sample-size formula itself is correct when the anticipated R-squared is supplied correctly.",
    "anchors": [
        {
            "exact_quote": "Similarly, for an exponential survival model (equivalent to a Poisson model with ln (survival time) as an offset), the",
            "location": "Section 3.1, introduction to Equation (13)",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "ln Lnull = E ln(λ) + λT = E ln",
            "location": "Section 3.1, Equation (13)",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "Recall that ln Lnull is derivable from other information, eg, using Equations (12) or (13) for logistic and exponential",
            "location": "Section 3.2, use of Equation (13) in later conversions",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "The sample size was 1200 participants, with a median follow-up of 22 months, a total of 2483 person-years",
            "location": "Section 5.2, Ensor et al. model description (inputs used to illustrate Equation (13))",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        },
        {
            "exact_quote": "+ E = 161 ln(161∕2483) + 161 = −279.47,",
            "location": "Section 5.2, Step 2 calculation of the null log-likelihood",
            "source_kind": "text",
            "file_path": "parsed/paper.md"
        }
    ],
    "math_or_logic_trace": "For an exponential survival model, an event at time t contributes ln(lambda) - lambda*t to the log-likelihood and a censored observation contributes -lambda*t. Summing over all participants (dropping any event-time constant consistently from both the null and full models, as the paper itself instructs) gives ln L(lambda) = E ln(lambda) - lambda*T. The derivative is E/lambda - T, which is zero at lambda_hat = E/T, giving ln Lnull = E ln(E/T) - E. Equation (13) as printed instead has +lambda*T, hence +E at lambda_hat; its derivative E/lambda + T is positive for every lambda > 0, so the printed expression is unbounded above and has no maximiser, confirming the sign cannot be correct. The error is 2E in lnLnull. With the paper's survival numbers E=161, T=2483, n=1200: printed lnLnull=-279.4668 and, by Equation (23), max(R2_CS)=1-exp(2*(-279.4668)/1200)=0.372353; correct lnLnull=-601.4668 and max=0.633019. Equation (26) then requires shrinkage >= R2_CS_adj/(R2_CS_adj+0.05*max): for R2_CS_adj=0.051 this changes from 0.7326 (printed) to 0.6171 (correct), and for an illustrative R2_CS_adj=0.20 it changes from 0.9148 (printed, above the 0.90 criterion (i) threshold) to 0.8634 (correct, below it), so the sign error can change which criterion drives the minimum sample size for survival models. It does not affect binary models via Equation (12), nor Equation (11) itself when R2_CS_adj is correctly prespecified.",
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": []
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": None,
    "checks_performed": [
        "Re-derived Equations (3)-(11) for criterion (i) and recomputed the hypothetical illustration p=20, anticipated R2=0.1, shrinkage 0.9: n=1698.04, matching the paper's 1698; EPP translations at outcome proportions 0.1 and 0.3 are 8.49 and 25.47, matching 8.5 and 25.5.",
        "Re-derived Equations (24)-(26) for criterion (ii) and recomputed its examples: R2_adj=0.1 with maximum 0.33 requires shrinkage >=0.858, and R2_adj=0.2 requires >=0.924; at the Equation (26) threshold the apparent-adjusted Nagelkerke difference is exactly 0.05.",
        "Recomputed Equation (27) values: margin 0.05 at outcome proportion 0.5 gives 384.16 (paper rounds up to 385), at 0.1 gives 138.30 (139), at 0.2 gives 245.86 (246), and at 0.174 gives 220.85 (221).",
        "Recomputed the Equation (28) survival example (rate 0.10, t=10, T=2366 person-years): F(10)=0.6321 and 95% interval 0.5821 to 0.6761, differences 0.0500 and 0.0440, matching the paper.",
        "Checked Equation (12) and Equation (23) logistic maxima: outcome proportion 0.5 with n=100 gives lnLnull=-69.315 and maximum 0.75; proportion 0.05 gives maximum 0.328 (paper 0.33) and proportion 0.01 gives 0.106 (paper 0.11).",
        "Checked the Section 3 conversion algebra for Nagelkerke (Equations 14-15), McFadden (Equation 16), O'Quigley (Equations 17-18) and Royston/D (Equations 19-21) by round-trip recomputation; e.g. a Royston R2 of 0.229 converts to O'Quigley R2 0.328, LR about 64.0-64.1 with E=161, and Cox-Snell R2 about 0.052 with n=1200, as in the paper.",
        "Recomputed every Table 2 row from Equation (22) for D and Equation (21) for R2_D for C=0.50 to 0.92; all values match the table within rounding (largest D difference about 0.001).",
        "Checked Table 1 shrinkage multiplications by 0.903: the penalised coefficients agree with the unpenalised coefficients multiplied by 0.903 to within 0.001 at the displayed precision, and the intercept is correctly re-estimated rather than simply multiplied.",
        "Recomputed Equation (13) from first principles (standalone script in the ticket): the printed plus sign gives lnLnull=-279.4668 and maximum R2=0.372353 for E=161, T=2483, n=1200, whereas the correct exponential log-likelihood gives -601.4668 and 0.633019; this is the ticket opened.",
        "Triaged forensics flag flg_243d7e942e25 as a false positive: the 96 individuals are the hypothetical criterion (iii) sample size for margin of error 0.1 at outcome proportion 0.5 (continuous value 96.04), unrelated to the 4286-participant survival worked example, so there is no sample-size drift or attrition to ticket."
    ]
}

out = root / 'analysis/pkt_d152cf4f62cb_submission.json'
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print(out)
print(stdout)
