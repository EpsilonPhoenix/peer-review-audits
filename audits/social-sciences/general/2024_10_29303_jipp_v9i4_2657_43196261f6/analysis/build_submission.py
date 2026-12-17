import json, pathlib
base = pathlib.Path("analysis")

script1 = (base / "verify_chi2.py").read_text()
script2 = (base / "verify_saturation_conclusion.py").read_text()
script3 = (base / "verify_disproportionate.py").read_text()

stdout1 = """alpha=0.01 paper=6.634 correct_df1=6.634897 implied_alpha=0.010005
alpha=0.05 paper=3.841 correct_df1=3.841459 implied_alpha=0.050014
alpha=0.10 paper=2.076 correct_df1=2.705543 implied_alpha=0.149632
N=10000 P=0.5 d=0.05
n_using_paper_2.076=203.3978 round_up=204
n_using_correct_2.705543=263.4529 round_up=264
shortfall_percent=22.80
large_N_ratio_paper_to_correct=0.767313"""

stdout2 = """abstract_relies_on_saturation=True
conclusion_not_determined_by_saturation=True
direct_contradiction=True"""

stdout3 = """stratum_A N=900 n=90 inclusion_probability=0.10
stratum_B N=100 n=90 inclusion_probability=0.90
all_probabilities_equal=False
A disproportionate design can therefore be probability sampling with unequal chances."""

submission = {
    "new_tickets": [
        {
            "violation_type": "math_derivation_error",
            "severity": "high",
            "title": "Wrong 10% chi-square constant in Equations (1) and (2)",
            "headline": "The 10 percent chi-square value used in both sample-size formulas is too low, so following it produces samples that are too small.",
            "impact_tier": "major",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": "Equations (1) Krejcie & Morgan and (2) Isaac & Michael list a chi-square value of 2.076 for a 10% error level. For one degree of freedom the correct 10% critical value is about 2.706, and 2.076 actually matches an error level near 15%. The 1% and 5% values printed nearby are correct, so the error is specific to the 10% option, but it is repeated under both formulas. A reader who chooses the 10% option will compute a materially smaller minimum sample than the formula intends (illustrated in the verification script: 204 rather than 264 people, rounded up, for a population of 10,000 with the paper's P=0.5 and d=0.05). The constant should be corrected to 2.706.",
            "anchors": [
                {
                    "exact_quote": "6,634; 5% = 3,841; 10% = 2,076)",
                    "location": "HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (1) Krejcie & Morgan, symbol list",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "6,634; 5% = 3,841; 10% = 2,076)",
                    "location": "HASIL DAN PEMBAHASAN - Menentukan Ukuran Sampel, Equation (2) Isaac dan Michael, symbol list",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "For one degree of freedom the critical value is chi2.ppf(1-alpha, 1): alpha=0.01 gives 6.634897 (paper 6.634, correct), alpha=0.05 gives 3.841459 (paper 3.841, correct), alpha=0.10 gives 2.705543, not the paper's 2.076. The paper value implies alpha = chi2.sf(2.076, 1) = 0.149632, i.e. about 15%. Plugging the two constants into Equation (1) with an illustrative N=10000, P=0.5, d=0.05 gives n=203.3978 (204 rounded up) with 2.076 versus n=263.4529 (264 rounded up) with 2.705543, a 22.80% shortfall; for large N the ratio approaches 2.076/2.705543 = 0.767313.",
            "verification_script": script1,
            "verification_stdout": stdout1,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "high",
            "title": "Conclusion reverses the paper's saturation statement for qualitative research",
            "headline": "The conclusion states the opposite of the paper's own rule that qualitative sample size is set by data saturation.",
            "impact_tier": "major",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "summary": "The abstract says qualitative research relies on the data-saturation principle, and the body repeats that qualitative sample size is not governed by a fixed mathematical formula but grows until no new information appears. The conclusion, however, reads (in translation) 'whereas in qualitative research [sample size] is not determined based on the data saturation principle,' which negates the paper's central contrast with quantitative research. As printed, a reader citing the conclusion would report the reverse of the guidance given everywhere else in the paper. The stray negation needs to be removed or the sentence rewritten so the conclusion matches the abstract and body.",
            "anchors": [
                {
                    "exact_quote": "sementara penelitian kualitatif mengandalkan prinsip saturasi data. Temuan",
                    "location": "Abstract",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Sedangkan pada penelitian kualitatif tidak",
                    "location": "KESIMPULAN",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "ditentukan berdasarkan prinsip saturasi data.",
                    "location": "KESIMPULAN",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "The abstract asserts that qualitative research relies on ('mengandalkan') the saturation principle. The conclusion sentence joins 'pada penelitian kualitatif tidak' with 'ditentukan berdasarkan prinsip saturasi data' to assert that qualitative sample size is NOT ('tidak') determined based on the saturation principle. The hardcoded-sentence verification script returns abstract_relies_on_saturation=True, conclusion_not_determined_by_saturation=True, and direct_contradiction=True: the conclusion as printed is the negation of the abstract/body claim that anchors the paper's quantitative-versus-qualitative contrast.",
            "verification_script": script2,
            "verification_stdout": stdout2,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Probability sampling defined as equal chance, contradicting disproportionate stratified sampling",
            "headline": "Probability sampling does not require equal chances for everyone, even though the paper defines it that way and then describes a design with unequal chances.",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "summary": "The sampling section defines probability sampling as a method in which every population element has the same chance of being selected. Later, the paper correctly presents disproportionate stratified random sampling as a probability technique in which the researcher deliberately gives more emphasis to particular strata. When strata of different sizes are emphasised differently, members of different strata have different known selection probabilities, so equal chance is not a defining requirement of probability sampling; a known, non-zero chance is. The definition should be corrected so readers do not misclassify unequal-probability probability designs as non-probability sampling.",
            "anchors": [
                {
                    "exact_quote": "Teknik sampling probabilitas adalah metode di",
                    "location": "HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "peluang yang sama untuk dipilih. Teknik ini",
                    "location": "HASIL DAN PEMBAHASAN - Teknik Penentuan Sampel",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "disproportionate stratified sampling, jumlah",
                    "location": "HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "memberikan penekanan lebih pada strata tertentu",
                    "location": "HASIL DAN PEMBAHASAN - Teknik Sampling Probabilitas, 3. Stratified Random Sampling",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "The paper defines probability sampling by equal selection chances, yet describes disproportionate stratified sampling (listed as a probability technique) as giving more emphasis to particular strata. A minimal counterexample consistent with that description: stratum A with N=900 sampled at n=90 has inclusion probability 90/900=0.10, while stratum B with N=100 sampled at n=90 has inclusion probability 90/100=0.90. Selection is random within each stratum, so the design is probability sampling, but the chances are unequal (all_probabilities_equal=False in the script). Equal probability is therefore sufficient in simple random sampling but not necessary for probability sampling in general.",
            "verification_script": script3,
            "verification_stdout": stdout3,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Checked every chi-square constant printed under Equations (1) and (2) and every Z constant printed under Equation (3) against scipy chi-square (1 df) and normal quantiles: the 1% and 5% chi-square values and all three Z values (90%=1.65, 95%=1.96, 99%=2.58) are correct within rounding, while the 10% chi-square value 2.076 is wrong (correct 2.705543).",
        "Recomputed the Krejcie & Morgan arithmetic with the paper constant versus the correct constant for an illustrative population of 10,000 (P=0.5, d=0.05) and quantified the shortfall; all numbers are hardcoded in the standalone verification script.",
        "Checked the algebraic structure of Equations (1)-(4), including the Cochran form Z^2pq/e^2 and the Warwick & Linenger denominator 0.90 x 0.95 = 0.855; no additional arithmetic error was found there.",
        "Treated the listed d values (0.001, 0.05, 0.1) as user-chosen precision inputs rather than fixed constants, so no ticket was opened on that basis.",
        "Cross-checked the Abstract and body statements on qualitative data saturation against the KESIMPULAN section and found the printed conclusion negates them.",
        "Cross-checked the definition of probability sampling (equal chance for every element) against the paper's own description of disproportionate stratified random sampling as a probability technique with deliberate emphasis on particular strata.",
        "Reviewed forensics.json (statcheck, grim, table_math, sample_drift, p_density, retractions, prompt_injection, seeded_rng, matrix_sem; 0 flags) and confirmed the paper reports no test statistics, p-values, regression output, or empirical participant counts to recheck; the sole extracted table contains the journal header and article-history dates, not results."
    ]
}

out = pathlib.Path("/tmp/apr-swarm-work/paper_eb15b8f5e609/data/papers/10_29303_jipp_v9i4_2657_43196261f6/analysis/pkt_8a4b5db6509f_submission.json")
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n")
print(f"wrote {out}")
