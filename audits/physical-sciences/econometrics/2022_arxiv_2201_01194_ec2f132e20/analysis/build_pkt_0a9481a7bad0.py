import json
import subprocess
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
paper_text = (root / "parsed/paper.md").read_text(encoding="utf-8")

anchor1 = "where $R_{i,t} = t - G_i +1$ is the time relative to treatment (e.g. $R_{i,t}=1$ in the first treated period for unit $i$), and the summation runs over all possible values of $R_{it}$ except for 0."
anchor2 = "if $\\tau_{i,t}(g) = \\sum_{s\\geq0} \\tau_{s} 1[t-g = s]$, so all units have treatment effect $\\tau_s$ in the $s$-th period after treatment, then $\\beta_s = \\tau_s$"
assert anchor1 in paper_text, "anchor1 not found verbatim"
assert anchor2 in paper_text, "anchor2 not found verbatim"

script_path = root / "analysis/verify_dynamic_index_shift.py"
script = script_path.read_text(encoding="utf-8")
stdout = subprocess.run([sys.executable, str(script_path)], check=True, capture_output=True, text=True).stdout

submission = {
    "new_tickets": [
        {
            "violation_type": "math_derivation_error",
            "severity": "low",
            "title": "Dynamic TWFE coefficients are shifted by one period relative to the stated effect labels",
            "summary": "In the dynamic (event-study) regression, the period just before treatment is the omitted baseline and is labeled 0, so the first treated period is labeled 1. The paper defines the effect in the first treated period with subscript 0 (counting periods since treatment starting at 0), but then says the regression coefficient with subscript s equals that effect. Those two numbering systems are off by one: the coefficient labeled 1 is the first-period effect, not the effect labeled 1 in the other system. This is a labeling inconsistency only; it does not change the paper's main warning that dynamic coefficients can be contaminated when effects differ across adoption cohorts.",
            "headline": "A one-period labeling mix-up in the dynamic effects example",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": anchor1,
                    "location": "Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE)",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": anchor2,
                    "location": "Relaxing assumptions on treatment assignment and timing - Interpreting the estimand of two-way fixed effects models (Dynamic TWFE)",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": "The paper defines relative time as R = t - G + 1, with R = 1 in the first treated period, and omits R = 0, which is the last pre-treatment period. It separately defines a dynamic effect tau_s for s = t - g >= 0, so the first treated period (t = g) has s = 0 and effect tau_0. The dummy for that same period in the regression is 1[R = 1], whose coefficient is beta_1. Hence beta_1 must equal tau_0 under cohort-homogeneous dynamic effects, and in general beta_{s+1} = tau_s. The stated equality beta_s = tau_s instead assigns tau_0 to the omitted beta_0 and predicts beta_1 = tau_1. A noiseless simulation with tau_0=2, tau_1=5, tau_2=9, tau_3=14 for cohorts treated in periods 3, 4, 5 plus a never-treated cohort recovers beta_1=2, beta_2=5, beta_3=9, beta_4=14, confirming the one-period shift. The shift does not overturn the contamination conclusion for cohort-heterogeneous effects; it only mislabels the homogeneous-case mapping.",
            "verification_script": script,
            "verification_stdout": stdout,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Re-read the staggered-timing sections (static TWFE, dynamic TWFE, diagnostic approaches, Callaway-Sant'Anna, imputation/BJS, other related estimators including Sun-Abraham, de Chaisemartin-D'Haultfoeuille and stacking, and the staggered-timing Recommendations) and checked each displayed formula for sign, baseline-period and control-group consistency.",
        "Verified the static TWFE Frisch-Waugh-Lovell algebra and the two-way fixed-effects projection formula for the treatment indicator on a balanced synthetic staggered panel: the residualized-indicator formula and predicted-value formula matched the regression projection to numerical precision (maximum difference about 8e-16), and predicted values above 1 occurred for early-treated units in late periods, confirming the negative-weight mechanism described for claim C2 rather than refuting it.",
        "Simulated the homogeneous dynamic-effects case with effects 2, 5, 9 and 14 in periods since treatment 0-3 and fitted the exact dynamic specification defined in the paper (relative time starting at 1 in the first treated period, relative time 0 omitted); the recovered coefficients were 2, 5, 9 and 14 under labels 1-4, which identifies the one-period subscript shift reported in the ticket and otherwise confirms that the dynamic specification recovers a common dynamic effect under cohort homogeneity.",
        "Checked the Callaway-Sant'Anna group-time identification algebra: for a cohort first treated at g and a comparison cohort with g' > t, both groups are untreated in periods g-1 and t for the control cohort, so the stated difference-in-differences for ATT(g,t) and its sample analog have the correct sign and baseline; averaging over comparison cohorts with g' > t preserves the identity.",
        "Checked the three-period Callaway-Sant'Anna versus Borusyak-Jaravel-Spiess example numerically with hardcoded group-period means: the last-pre-period baseline formula and the average-of-pre-periods baseline formula reproduced the paper's expressions, confirming the stated efficiency/assumption tradeoff description and finding no sign error.",
        "Audited Table 1 row by row (heterogeneity-robust staggered estimators, DiD with covariates, TWFE diagnostics, and parallel-trends diagnostics): the package/software pairings and method descriptions match the estimators and diagnostics named in the corresponding text sections, and the table contains no estimates, standard errors, sample sizes or totals that could be checked for arithmetic, GRIM or statcheck errors.",
        "Reviewed the deterministic forensics summary (0 flags) and confirmed it is consistent with the paper type: this is a methodological review/survey with one software-listing table and no replication dataset or estimation sample, so there were no original empirical results to replicate and no sample-size drift to test.",
        "Checked the staggered-timing Recommendations against the preceding analysis: the statements that conventional TWFE makes forbidden comparisons with already-treated units, can assign negative weights and can have the wrong sign under growing positive effects, and that clean-control estimators make comparisons and weights transparent, follow from the verified static/dynamic decompositions; apart from the minor dynamic-label shift, no contradiction was found."
    ]
}

out = root / "analysis/pkt_0a9481a7bad0_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
print(f"stdout captured ({len(stdout)} chars):")
print(stdout)
