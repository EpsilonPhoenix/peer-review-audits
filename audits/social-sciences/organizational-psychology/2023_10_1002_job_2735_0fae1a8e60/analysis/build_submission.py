import json, subprocess, sys, pathlib, textwrap

script1 = r'''
# Standalone verification for the included-study count mismatch.
# Numbers transcribed from the paper itself:
# - Section 2.1 (Search strategy): "we included 68 empirical articles"
# - Table 1 theme counts: Theme 1 n=20, Theme 2 n=9, Theme 3 n=15, Theme 4 n=15, Theme 5 n=9
# - References: "References with an asterisk (*) identify studies included in the review."
#   Counting every asterisk-marked reference entry gives the 63 entries listed below.
#   (64 asterisk characters in the References section in total, minus 1 in the
#    definitional "(*)" = 63 marked entries.)
marked_included_entries = [
    "Acemoglu et al. (2022)",
    "Akhtar et al. (2019)",
    "Allen & Choudhury (2022)",
    "Anicich (2022)",
    "Arias-Perez & Velez-Jaramillo (2022)",
    "Baabdullah et al. (2021)",
    "Bader & Kaiser (2019)",
    "Balakrishnan & Dwivedi (2021)",
    "Brougham & Haar (2020)",
    "Bucher et al. (2021)",
    "Candrian & Scherer (2022)",
    "Cao et al. (2021)",
    "Chatterjee, Chaudhuri et al. (2021)",
    "Chatterjee, Rana et al. (2021)",
    "Chowdhury et al. (2022)",
    "Ding (2021)",
    "Duggan et al. (2022)",
    "Egana-del Sol et al. (2022)",
    "Fossen & Sorgner (2022)",
    "Fumagalli et al. (2022)",
    "Galiere (2020)",
    "Glavin et al. (2021)",
    "Gonzalez et al. (2022)",
    "Granulo et al. (2021)",
    "Haesevoets et al. (2021)",
    "Heiland (2022)",
    "Holm & Lorenz (2022)",
    "Huang (2022)",
    "Innocenti & Golin (2022)",
    "Jaiswal et al. (2022)",
    "Kawaguchi (2021)",
    "Keding & Meissner (2021)",
    "Kim et al. (2022)",
    "Koo et al. (2021)",
    "Kougiannou & Mendonca (2021)",
    "Leonard & Tyers (2021)",
    "Lingmont & Alexiou (2020)",
    "Lloyd & Payne (2019)",
    "Luo et al. (2021)",
    "Malik et al. (2022)",
    "Marikyan et al. (2022)",
    "Meijer et al. (2021)",
    "Newman et al. (2020)",
    "Nguyen & Malik (2022a)",
    "Nguyen & Malik (2022b)",
    "Pemer (2021)",
    "Pethig & Kroenung (2022)",
    "Qiu et al. (2022)",
    "Reid-Musson et al. (2020)",
    "Schaupp (2022)",
    "Sowa et al. (2021)",
    "Sun et al. (2023)",
    "Suseno et al. (2022)",
    "Terry et al. (2022)",
    "Tomprou & Lee (2022)",
    "Tong et al. (2021)",
    "Trocin et al. (2021)",
    "van den Broek et al. (2021)",
    "Veen et al. (2020)",
    "Verma & Singh (2022)",
    "Walkowiak (2021)",
    "Wood et al. (2019)",
    "Yang (2022)",
]
claimed_included = 68  # Section 2.1
theme_counts_table1 = [20, 9, 15, 15, 9]  # Table 1, Themes 1-5
asterisk_characters_in_references = 64
definitional_asterisks = 1  # the "(*)" in the sentence defining the marker

marked_from_list = len(marked_included_entries)
marked_from_asterisks = asterisk_characters_in_references - definitional_asterisks
print(f"claimed_included_Section2.1 = {claimed_included}")
print(f"sum_Table1_theme_counts = {sum(theme_counts_table1)} (20+9+15+15+9)")
print(f"asterisk_marked_entries_listed = {marked_from_list}")
print(f"asterisk_marked_entries_by_character_count = {marked_from_asterisks} (64-1)")
print(f"discrepancy_claimed_minus_marked = {claimed_included - marked_from_list}")
assert marked_from_list == 63
assert marked_from_asterisks == 63
assert sum(theme_counts_table1) == claimed_included
assert claimed_included - marked_from_list == 5
'''

script2 = r'''
# Standalone verification for Table 1, Theme 3 method percentages.
# Numbers transcribed from the paper itself:
# - Table 1, Theme 3 "Worker attitudes towards AI": "(n = 15 papers)"
# - Table 1, Theme 3 Methods used: "Surveys (87%)", "Ethnography (6.5%)", "Mixed method (6.5%)"
n = 15
reported = {"Surveys": 87.0, "Ethnography": 6.5, "Mixed method": 6.5}

print(f"n_theme3 = {n}")
for label, pct in reported.items():
    print(f"{label}: reported {pct}% -> implied papers = {pct * n / 100}")

# No whole number of papers out of 15 can give 6.5% at 0dp or 1dp rounding.
sols_0dp = [k for k in range(n + 1) if round(k * 100 / n) == 6.5]
sols_1dp = [k for k in range(n + 1) if round(k * 100 / n, 1) == 6.5]
print(f"integer_k_giving_6.5pct_round0dp = {sols_0dp}")
print(f"integer_k_giving_6.5pct_round1dp = {sols_1dp}")

# Closest integer allocation summing to 15 is 13 surveys, 1 ethnography, 1 mixed method.
closest = [13, 1, 1]
print(f"closest_integer_counts = {closest} (sum={sum(closest)})")
print(f"closest_integer_percentages = {[round(k * 100 / n, 2) for k in closest]}")
# 1/15 = 6.666...% -> 6.7% at 1dp (or 7% at 0dp), never 6.5%. 13/15 = 86.67% -> 87% only at 0dp.
assert sols_0dp == []
assert sols_1dp == []
assert abs(1 * 100 / n - 6.5) > 0.16
print("result: 6.5% is impossible for any integer count out of 15 papers")
'''

def run(code):
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True)
    print(p.stdout)
    if p.returncode != 0:
        print(p.stderr, file=sys.stderr); raise SystemExit(p.returncode)
    return p.stdout.strip()

out1 = run(script1)
out2 = run(script2)

submission = {
    "new_tickets": [
        {
            "violation_type": "sample_size_drift",
            "severity": "high",
            "title": "Included-study count does not match the studies marked as included in the references",
            "headline": "The review claims 68 included papers, but only 63 are marked as included",
            "impact_tier": "major",
            "summary": "Section 2.1 of the paper says the search ended with 68 empirical articles included, and the five theme counts in Table 1 (20 + 9 + 15 + 15 + 9) also sum to 68. However, the References section says an asterisk identifies studies included in the review, and only 63 reference entries carry that asterisk (64 asterisk characters in total, minus the one in the defining sentence itself). Five of the supposedly included studies therefore cannot be identified from the paper's own marking system, so the evidence base behind the five themes, and the denominators used for the Table 1 percentages, cannot be reproduced from the paper as published.",
            "claim_ids": ["C1", "C2", "C3", "C4", "C5"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": "we included 68 empirical articles to maintain our empirical focus.",
                    "location": "Section 2.1 Search strategy",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "References with an asterisk (*) identify studies included in the review.",
                    "location": "References",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "(n = 20 papers)",
                    "location": "Table 1, Theme 1 Human-AI collaboration",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "(n = 15 papers)",
                    "location": "Table 1, Theme 3 Worker attitudes towards AI",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Stated included sample: Section 2.1 reports 1730 initial articles -> 363 after journal-quality screening -> 97 relevant -> 'we included 68 empirical articles'. Table 1 theme counts 20 (Theme 1) + 9 (Theme 2) + 15 (Theme 3) + 15 (Theme 4) + 9 (Theme 5) = 68, matching the stated total. Marked included sample: the References sentence defines the asterisk as the marker for included studies. Counting asterisk-marked reference entries gives 63 entries (the list embedded in the verification script, which includes both Nguyen & Malik 2022a and 2022b and both Chatterjee et al. 2021 papers as separate entries); equivalently, 64 asterisk characters appear in the References section, one of which is the asterisk inside the defining sentence '(*)', leaving 63. 68 claimed - 63 marked = 5 included studies that are counted in the text and in Table 1 but are not identifiable as included from the reference marking. No passage explains the five-study gap, so a reader cannot reconstruct which papers form the corpus for any theme.",
            "verification_script": script1.strip(),
            "verification_stdout": out1,
            "related_flag_ids": []
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Theme 3 method percentages are impossible for a denominator of 15 papers",
            "headline": "Theme 3's method percentages cannot be made from its 15 papers",
            "impact_tier": "minor",
            "summary": "Table 1 lists Theme 3 (Worker attitudes towards AI) as 15 papers, with methods reported as Surveys 87%, Ethnography 6.5% and Mixed method 6.5%. Those percentages imply 13.05, 0.975 and 0.975 papers respectively, which cannot be counts of whole papers. The closest whole-paper split, 13 surveys, 1 ethnography and 1 mixed-method paper, gives 86.7%, 6.7% and 6.7%, not 87%, 6.5% and 6.5%. The error is confined to how Theme 3's methods are described in Table 1; it does not change the substantive Theme 3 finding that this literature is dominated by surveys, but the published percentages are arithmetically wrong for the stated denominator.",
            "claim_ids": ["C3"],
            "direction": "neutral",
            "anchors": [
                {
                    "exact_quote": "Surveys (87%)",
                    "location": "Table 1, Theme 3 Worker attitudes towards AI, Methods used",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Ethnography (6.5%)",
                    "location": "Table 1, Theme 3 Worker attitudes towards AI, Methods used",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "(6.5%)",
                    "location": "Table 1, Theme 3 Worker attitudes towards AI, Methods used (Mixed method)",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "(n = 15 papers)",
                    "location": "Table 1, Theme 3 Worker attitudes towards AI",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Denominator: Table 1 gives Theme 3 n = 15 papers. Reported percentages: 87%, 6.5%, 6.5% (sum = 100%). Implied counts: 0.87*15 = 13.05; 0.065*15 = 0.975 (twice). Paper counts must be integers. Enumerating every integer k from 0 to 15, k/15*100 rounds to 6.5% at neither 0 decimal places (1/15 = 6.67% rounds to 7%) nor 1 decimal place (1/15 rounds to 6.7%); no integer k yields 6.5% under either rounding. The nearest feasible allocation is 13/1/1 papers = 86.67%/6.67%/6.67%. The other themes do not have this problem (for example Theme 1 percentages 35/25/25/15 are exactly 7/5/5/3 of 20, and Theme 4's 20/20/20/13/13/13% corresponds to 3/3/3/2/2/2 of 15, summing to 99% only through rounding), which isolates the fault to Theme 3's two 6.5% figures.",
            "verification_script": script2.strip(),
            "verification_stdout": out2,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Dismissed the single forensics sample_drift flag (363 to 15): Section 2.1 explains the flow 1730 initial articles -> 363 remaining after journal-quality screening -> 97 relevant articles -> 68 empirical articles included, and the 15 is the Theme 3 subset count in Table 1, so this is a screening-pool to theme-subset comparison, not unexplained attrition.",
        "Verified the stated corpus flow is monotonic (1730 -> 363 -> 97 -> 68) and that the Table 1 theme counts sum to the stated total (20+9+15+15+9=68).",
        "Counted asterisk-marked included studies in the References (63 marked entries; 64 asterisk characters including the one in the defining sentence) and compared them with the 68 empirical articles stated in Section 2.1, finding a five-study discrepancy documented in the first ticket.",
        "Ran integer-count (GRIM-style) checks on every Table 1 method percentage: Themes 1, 2 and 5 correspond exactly to whole-paper counts, Theme 4 corresponds to whole-paper counts with ordinary rounding (percentages sum to 99%), and only Theme 3 (87%, 6.5%, 6.5% of 15) is impossible for any whole-paper counts.",
        "Searched the paper for primary-study p-values, effect sizes, confidence intervals or regression coefficients to statcheck; none are reported because this is a narrative/systematic review synthesis, and the one quantitative estimate cited in the text (a 3.5% increase in worker demand attributed to Yang 2022 in Section 3.5.3) has no internal cross-check in the paper.",
        "Checked Table 2 (Future research pathways: Overview): it is a conceptual agenda table with levels, factors, outcomes and example questions and contains no numerical estimates to verify.",
        "Checked the five theme narratives (Sections 3.1-3.5) against Table 1 level examples (for example Theme 2 Group level: Nil and Organizational level: Nil matches Section 3.2 stating all its studies focus on perceptions at the individual level); no additional numeric inconsistencies were found beyond the two tickets opened."
    ]
}

out_path = pathlib.Path("analysis/pkt_28e1ae0a8afc_submission.json")
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("wrote", out_path)
