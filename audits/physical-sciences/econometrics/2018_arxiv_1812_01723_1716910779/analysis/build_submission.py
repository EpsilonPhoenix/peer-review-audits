import json, subprocess, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_2ed505307ab9/data/papers/arxiv_1812_01723_1716910779")
script = (root / "analysis/check_table3.py").read_text()
stdout = subprocess.run(["python3", "analysis/check_table3.py"], cwd=root, capture_output=True, text=True, check=True).stdout

ticket = {
    "violation_type": "non_significant_spin",
    "severity": "medium",
    "title": "Table 3 does not support an across-the-board bias-and-precision advantage over IPW",
    "summary": "The text states without qualification that the proposed doubly robust (DR) estimators share the favourable bias properties of Abadie's IPW estimator while having smaller standard errors than IPW estimators. Table 3 tells a mixed story once the standardized (Hajek) IPW estimator introduced in the same section is included: the generic DR estimator has a larger standard error than standardized IPW in 6 of the 9 sample-by-specification cells (in every DW and augmented-DW cell), a larger absolute evaluation bias in 5 of 9 cells, and is better on both criteria in only 2 of 9 cells. In the DW sample in particular, the DR point bias is larger in absolute value than plain IPW in all three specifications (for example 514 versus 97 under the augmented-DW specification, and 408 versus -34 under the DW specification). The claimed advantage over IPW is therefore specification- and version-dependent, not the general pattern the text presents; this weakens the empirical selling point in the NSW illustration, although it does not affect the paper's theoretical doubly robust consistency results.",
    "headline": "The new method's edge over a standard weighted method is overstated in the job-training results",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "anchors": [
        {
            "exact_quote": "Finally, note that our proposed DR DID estimators share the favorable bias",
            "location": "Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "standard errors than IPW estimators. When we compare $\\widehat{\\tau }^{dr,p}$",
            "location": "Empirical illustration section, discussion of Table 3 (tab:st-bias), final paragraph",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "the \\cite{Hajek1971} type IPW estimator $\\widehat{\\tau }_{std}^{ipw,p}$ as",
            "location": "Empirical illustration section, list of estimators compared",
            "source_kind": "text",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| Lin. | -871 | -901 | -1301 | -1108 | -1022 | 868 |  | 253 | 253 | -230 | 188 | 155 | 2092 |  | -434 | -441 | -831 | -516 | -515 | 1136 |",
            "location": "Table 3 (tab:st-bias), Lin. row",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| DW | -626 | -591 | -830 | -732 | -564 | 868 |  | 408 | 520 | 402 | -34 | 481 | 2092 |  | -246 | -176 | -264 | -495 | -223 | 1136 |",
            "location": "Table 3 (tab:st-bias), DW row",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
        {
            "exact_quote": "| ADW | -597 | -599 | -1041 | -685 | -558 | 868 |  | 514 | 524 | 27 | 97 | 502 | 2092 |  | -148 | -144 | -498 | -337 | -165 | 1136 |",
            "location": "Table 3 (tab:st-bias), ADW row",
            "source_kind": "table",
            "file_path": "parsed/paper.md",
        },
    ],
    "math_or_logic_trace": "True evaluation bias is 0, so in each of the 9 cells (3 samples x 3 specifications) the tabled estimate is the realized evaluation bias and its parenthetical number is the standard error. (1) Versus standardized IPW, which the text itself introduces as an IPW estimator: generic DR standard errors are 396 vs 398, 451 vs 452, 605 vs 607 (smaller, Lin. row) but 496 vs 487, 691 vs 672, 724 vs 718 (DW row) and 491 vs 485, 663 vs 653, 701 vs 700 (ADW row) - larger in 6/9 cells, i.e. in all DW/ADW cells. Absolute DR biases exceed standardized IPW in 5/9 cells (253>155, 626>564, 246>223, 597>558, 514>502). Both criteria favour DR in only 2/9 cells; neither favours DR in 4/9. (2) In the DW sample, absolute DR bias exceeds plain IPW in all 3 specifications (253>188, 408>34, 514>97), contradicting an unqualified claim to share IPW's favourable bias there. The script recomputes exactly these counts from the hardcoded Table 3 numbers.",
    "verification_script": script,
    "verification_stdout": stdout,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket],
    "clean_audit_summary": "Apart from the ticket above, the NSW illustration checked out on every reproducible dimension: all 54 bracketed relative biases in Table 3 recompute correctly (to the nearest percent, using benchmarks 886/1794/2748) apart from one cell within 1 percentage point, consistent with rounding from unrounded values; the outcome-regression estimator does have the smallest standard error in all 9 cells and is significantly downward biased in the Lalonde sample in all 3 specifications as stated; the improved DR estimator does have smaller standard errors than the generic DR in all DW and augmented-DW cells as stated; TWFE point estimates are invariant across specifications within each sample, which is expected because its covariates are time-invariant and difference out, and its significance pattern matches the hedged text (significant in Lalonde and DW samples, not in Early RA); and plain IPW does have the largest (or tied-largest) standard error in 8-9 of 9 cells. No replication files are present in the workspace, so the NSW estimates themselves could not be re-estimated from raw data; all checks above are internal-consistency recomputations from the printed Table 3 numbers.",
    "checks_performed": [
        "Recomputed all 54 bracketed relative biases in Table 3 from the experimental benchmarks (Lalonde $886, DW $1794, Early RA $2748): 53 match the nearest percent exactly and the remaining cell (-1041, Lalonde ADW OR) is within 1 percentage point (-117.5% recomputed vs -118% printed), consistent with computation from unrounded values; no ticket opened.",
        "Recomputed t-ratios (estimate/standard error) for all 54 Table 3 cells: OR in the Lalonde sample is significant in all 3 specifications (t=-3.72,-2.31,-2.91) as claimed; TWFE is significant in the Lalonde (t~2.4-2.5) and DW (t~4.4-4.6) samples but never in Early RA (t~1.5), consistent with the text's hedged 'usually'; generic and improved DR are significantly biased only in the Lalonde linear specification.",
        "Checked precision rankings: OR has the smallest standard error in 9/9 cells; plain IPW has the largest or tied-largest standard error in 8/9 cells (TWFE largest in Early RA linear), supporting the hedged 'tend to have the largest' claim; improved DR standard error is below generic DR in 6/6 DW/ADW cells and mixed in the linear cells, supporting the text's 'particularly DW/augmented DW' statement.",
        "Checked bias/precision claims for DR versus both IPW versions cell by cell (see ticket and its standalone verification script): generic DR beats standardized IPW on both absolute bias and standard error in only 2/9 cells and has a larger standard error in all 6 DW/ADW cells; in the DW sample its absolute bias exceeds plain IPW in 3/3 specifications.",
        "Investigated the identical TWFE point estimates across specifications (868/2092/1136) with slightly varying standard errors: the TWFE equation includes time-invariant covariates that difference out of the change equation, so point invariance with specification-dependent residual-based standard errors is expected; dismissed as a parser/interpretation artefact, no ticket opened.",
        "Triaged forensics.json (0 flags across statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem) and confirmed no replication code or data are present in the workspace, so code-vs-table and raw-data re-estimation checks were not possible; sample construction, covariate lists and benchmark values were read directly from the empirical illustration section.",
        "Read the full empirical illustration section and Table 3 in parsed/paper.md and cross-checked every number cited in the extracted claim C5 (benchmarks and ranges) against the table; all cited values match.",
    ],
}

out = root / "analysis/pkt_391c31344898_submission.json"
out.write_text(json.dumps(submission, indent=2))
print(f"wrote {out}")
print(stdout)
