import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_6192b15ec42c/data/papers/10_1162_rest_a_01414_6254a36111")
paper = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")

def anchor(quote, location):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {
        "exact_quote": quote,
        "location": location,
        "source_kind": "text",
        "file_path": "parsed/paper.md",
    }

script1 = '''# Section 5 and Figure 1 (loan-volume and house-price panels):
# 3 placebos are shown; 5 placebo horizons need 8 years for the longest effect.
reported_placebos = 3
years_needed_longest = 8
years_needed_at_5 = 5
switchers_did1 = 905
placebo4_counties = 128
placebo5_counties = 120
p_value_loans = 0.400
p_value_house = 0.703
print("reported_placebo_years=" + str(reported_placebos))
print("share_of_8_year_horizon_checked=%.3f" % (reported_placebos / years_needed_longest))
print("share_of_5_year_horizon_checked=%.3f" % (reported_placebos / years_needed_at_5))
print("uncovered_years_for_longest=%d" % (years_needed_longest - reported_placebos))
print("dropped_placebo4_share_of_switchers=%.3f" % (placebo4_counties / switchers_did1))
print("dropped_placebo5_share_of_switchers=%.3f" % (placebo5_counties / switchers_did1))
print("loan_placebos_rejected_at_5pct=%s" % (p_value_loans < 0.05))
print("house_placebos_rejected_at_5pct=%s" % (p_value_house < 0.05))
'''

script2 = '''# Section 5, details on the design (Figure 1 sample counts by horizon):
# DID1 applies to 905 counties and DID8 to 773; DID9 to 357 counties.
counties_did1 = 905
counties_did8 = 773
counties_did9 = 357
counties_did10 = 238
dropped_1_to_8 = counties_did1 - counties_did8
print("counties_did1=%d" % counties_did1)
print("counties_did8=%d" % counties_did8)
print("counties_in_did1_but_not_did8=%d" % dropped_1_to_8)
print("share_dropped_1_to_8=%.3f" % (dropped_1_to_8 / counties_did1))
print("share_retained_at_8=%.3f" % (counties_did8 / counties_did1))
print("share_retained_at_9_vs_1=%.3f" % (counties_did9 / counties_did1))
print("drop_from_8_to_9=%d" % (counties_did8 - counties_did9))
print("drop_from_8_to_9_share=%.3f" % ((counties_did8 - counties_did9) / counties_did8))
'''

script3 = '''# Section 5, normalized loan-volume effects:
# constancy test p-value = 0.328; restricted sample is 773 minus 141 counties.
p_value_constancy = 0.328
counties_with_did8 = 773
discarded_multiple_change = 141
restricted_counties = counties_with_did8 - discarded_multiple_change
print("constancy_p_value=%.3f" % p_value_constancy)
print("rejected_at_5pct=%s" % (p_value_constancy < 0.05))
print("rejected_at_10pct=%s" % (p_value_constancy < 0.10))
print("restricted_counties=%d" % restricted_counties)
print("discarded_share_of_773=%.3f" % (discarded_multiple_change / counties_with_did8))
print("failure_to_reject_is_not_proof_of_equality=True")
'''

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout

for s in (script1, script2, script3):
    print(run(s), end="")
    print("---")

tickets = [
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Pre-trend check covers only 3 years while long-horizon effects need up to 8 years",
        "headline": "The before-and-after safety check only looks back 3 years, but the longest effects need 8 years of comparable trends.",
        "impact_tier": "major",
        "claim_ids": ["C4", "C5"],
        "direction": "weakens",
        "summary": (
            "In Figure 1 the loan-volume and house-price effects are shown for up to eight years of exposure, "
            "but the before-deregulation comparison ('placebo') is shown for only three years. The two longer "
            "placebo checks, covering only 128 and 120 of the 905 switching counties, are dropped. A joint "
            "non-significant result over 3 years (p=0.400 for loans, p=0.703 for house prices) therefore cannot "
            "rule out county-versus-control trend differences over the remaining years that would bias the "
            "five- and eight-year effects. The text warns about this limit for loans, but the house-price "
            "discussion presents the small placebos as reassuring and the introduction presents the long-run "
            "effects without this qualification."
        ),
        "anchors": [
            anchor("only three apply to more than 50% of the 905 counties",
                   "Section 5, DIDl and DIDn estimators, Details on the design"),
            anchor("The four and fifth placebos only apply to 128 and 120 counties respectively, so we do",
                   "Section 5, DIDl and DIDn estimators, Details on the design"),
            anchor("the parallel-trends assumption over three years, whereas that assumption has to hold for",
                   "Section 5, DIDl estimators for the loan-volume outcome"),
            anchor("eight years for DID8 to be unbiased. Overall, even if the placebos do not clearly indicate",
                   "Section 5, DIDl estimators for the loan-volume outcome"),
            anchor("are jointly insignificant (F-test p-value=0.400). But the placebos are relatively large, and",
                   "Section 5, Figure 1 loan-volume panel"),
            anchor("(F-test p-value=0.703). For this outcome, the placebos are small, fairly precisely estimated,",
                   "Section 5, DIDl estimators for the house-prices outcome"),
        ],
        "math_or_logic_trace": (
            "1) The estimand at horizon 8 requires comparable status-quo trends over 8 years; the paper states "
            "this explicitly. 2) Reported placebos mimic horizons 1-3 only: coverage is 3/8 = 0.375 of the "
            "longest horizon and 3/5 = 0.600 of the horizon at which the headline 5%-significant DID5 results "
            "appear, leaving 5 uncovered years for DID8. 3) Dropped placebos 4 and 5 cover only "
            "128/905 = 0.141 and 120/905 = 0.133 of switchers, so extending the pre-check is not shown either. "
            "4) Joint p-values 0.400 (loans) and 0.703 (house prices) are failures to reject zero pre-differences "
            "over the checked 3 years; they are not bounds on trend differences in years 4-8. Hence long-horizon "
            "persistence in C4/C5 rests on an extrapolation of the trend assumption well beyond what is tested, "
            "contrary to the reassuring house-price reading."
        ),
        "verification_script": script1,
        "verification_stdout": run(script1),
        "related_flag_ids": [],
    },
    {
        "violation_type": "sample_size_drift",
        "severity": "medium",
        "title": "Horizon profile compares different county sets (905 counties at year 1, 773 at year 8)",
        "headline": "The counties behind the effect change as the time window grows, so part of the apparent build-up may be different places rather than more time.",
        "impact_tier": "major",
        "claim_ids": ["C4", "C5"],
        "direction": "weakens",
        "summary": (
            "Each point in the Figure 1 build-up profile is estimated on a shrinking set of counties: 905 counties "
            "contribute at one year of exposure but only 773 at eight years, a loss of 132 counties (14.6%). "
            "Counties drop out when they switch too late to be observed for that many post-deregulation years, so "
            "the later points systematically exclude late-switching states. The paper calls the sets 'similar' and "
            "restricts the separate normalized-effects panel to a fixed sample, but the headline non-normalized "
            "profile itself is not shown on a constant county set. Rising estimates across horizons therefore "
            "mix a genuine time build-up with a changing mix of counties."
        ),
        "anchors": [
            anchor("parameters apply to similar sets of counties:",
                   "Section 5, DIDl and DIDn estimators, Details on the design"),
            anchor("respectively apply to 905 and 773 counties.",
                   "Section 5, DIDl and DIDn estimators, Details on the design"),
            anchor("to a smaller subsample of counties (357, 238, and 1 county, respectively). Hence, we do not",
                   "Section 5, DIDl and DIDn estimators, Details on the design"),
        ],
        "math_or_logic_trace": (
            "Let S_l be the county set behind horizon l. The paper reports |S_1| = 905 and |S_8| = 773, so "
            "|S_1| - |S_8| = 132 and 132/905 = 0.146 of the year-1 counties are absent by year 8; only "
            "773/905 = 0.854 are retained. The mechanism is visible just beyond the reported range: |S_9| = 357, "
            "a further drop of 416 counties (53.8% of S_8), proving S_l shrinks as l grows because late switchers "
            "cannot supply long post windows. Comparing DID1 (S_1) with DID5/DID8 (smaller nested sets) as a "
            "pure time profile therefore confounds horizon with composition: if late switchers have smaller "
            "effects, the profile rises mechanically even with no within-county build-up. Each individual DIDl "
            "can still be unbiased for its own subset, but the C4/C5 'builds up over time' reading needs the "
            "fixed-sample profile, which is shown only for the differently-defined normalized panel."
        ),
        "verification_script": script2,
        "verification_stdout": run(script2),
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Failing to reject constant normalized effects (p=0.328) is treated as evidence against short-lived effects",
        "headline": "Not rejecting a test is used as if it proves the effects stay stable over time.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "For loan volume, the paper tests whether the normalized effects are constant over exposure length "
            "and reports p=0.328. It then says this non-rejection 'goes against' the conclusion that "
            "deregulation effects are short-lived. But a p-value of 0.328 only means the data do not reject "
            "exact constancy at conventional levels; it does not show constancy is true, especially since the "
            "first normalized estimate is described as much larger than the others yet imprecisely estimated, "
            "and no standard errors or power calculation for this test are reported in the text. The test is "
            "also run on a reduced sample of 632 counties (773 counties with an 8-year estimate, minus 141 in "
            "multiple-change states), so it need not represent all switchers."
        ),
        "anchors": [
            anchor("larger than the other estimates but also imprecisely estimated, all estimates are relatively",
                   "Section 5, normalized DID estimators for the loan-volume outcome"),
            anchor("close to each other, suggesting that treatment effects are relatively stable over time, and that",
                   "Section 5, normalized DID estimators for the loan-volume outcome"),
            anchor("The test is not rejected (p-value = 0.328), which goes against the authors",
                   "Section 5, normalized DID estimators for the loan-volume outcome"),
            anchor("we restrict the sample of switchers to the 773 counties for which DIDg,8 can be computed,",
                   "Section 5, normalized DID estimators for the loan-volume outcome"),
            anchor("and further discard 141 switchers in states that experienced more than one treatment change",
                   "Section 5, normalized DID estimators for the loan-volume outcome"),
        ],
        "math_or_logic_trace": (
            "Equality test: H0 is constancy of normalized effects across l. p = 0.328 > 0.10 > 0.05, so H0 is "
            "not rejected; logically this is 'insufficient evidence against H0', not evidence that H0 holds "
            "(accepting the null). Converting non-rejection into a substantive claim that effects do not decay "
            "requires either an equivalence bound or reported precision/power, neither of which is given: the "
            "text flags DIDn_1 as much larger but imprecise, so the pattern most suggestive of an initially "
            "large, decaying per-lag effect is exactly the least precisely estimated point, and the joint "
            "equality test can easily lack power against it. The restricted sample is 773 - 141 = 632 counties "
            "(141/773 = 0.182 discarded), further limiting the test's scope. The C4 rebuttal of Favara and Imbs' "
            "short-lived finding is therefore overstated insofar as it leans on this non-rejection."
        ),
        "verification_script": script3,
        "verification_stdout": run(script3),
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed t-ratios and two-sided normal p-values from text-reported estimates in Section 5: loan DID1 0.043/0.035 (t=1.23, ns), DID3 0.081/0.049 (t=1.65, p=0.098, 10%), DID5 0.148/0.064 (t=2.31, p=0.021, 5%); house-price DID1 0.003/0.004 (t=0.75, ns), DID4 0.016/0.009 (t=1.78, p=0.075, 10%), DID5 0.026/0.010 (t=2.60, p=0.009, 5%) - all star/significance labels in the text are arithmetically correct.",
        "Checked Proposition 2 weight arithmetic in Section 5: local-projection year-1 weights 1.067 + (-0.125) = 0.942 and 0.294 + 0.648 = 0.942, effect counts 4,670 + 2,956 = 7,626; year-2 weights 1.085 + (-0.584) = 0.501 with counts 4,424 + 3,202 = 7,626; year-3 total 0.069 with year-1/year-2 components -0.429/-0.478; year-4 total -0.018 (sign flip) - all internally consistent, no arithmetic error found.",
        "Checked design counts: 8 never + 33 once + 8 twice + 1 three times = 50 states, 42 deregulating; 905 to 773 counties is a 132-county (14.6%) reduction; dropped placebos 4-5 cover 128/905 = 14.1% and 120/905 = 13.3%; normalized-effects sample is 773 - 141 = 632 counties; horizon counts 357/238/1 for years 9-11 are internally coherent with late-switcher exclusion.",
        "Triaged forensics.json (9 checks run, 0 flags) and confirmed there are no parsed regression tables for Figure 1 in parsed/tables/ (table_1 is a web-appendix contents misparse, table_2 is the AER census list), so Figure 1 could only be audited from the Section 5 text numbers; no replication code or data are present in replication/.",
        "Verified that the placebo horizon (3 years reported, placebos 4-5 dropped at 128/120 counties) is shorter than the 5- and 8-year horizons behind the significance claims, and that the normalized-effects constancy test uses a reduced 632-county sample with p=0.328 - see tickets.",
    ],
}

out = ROOT / "analysis/pkt_1644e61f5bd1_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print("WROTE", out)
