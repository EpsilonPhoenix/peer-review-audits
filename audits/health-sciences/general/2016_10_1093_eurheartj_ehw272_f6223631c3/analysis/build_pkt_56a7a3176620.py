import json, subprocess, pathlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_e59496aed12d/data/papers/10_1093_eurheartj_ehw272_f6223631c3")
paper_lines = (root / "parsed/paper.md").read_text().splitlines()

def quote(start, end=None):
    # 1-based inclusive line numbers; join with newline exactly as in file
    if end is None:
        end = start
    return "\n".join(paper_lines[start-1:end])

def run(script):
    r = subprocess.run(["python3", "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout

script1 = '''# Standalone check of the LDL-C goal wording in Section 4 / Tables 10-11.
# Hardcoded numbers from the guideline:
#  VERY HIGH risk: goal <1.8 mmol/L or at least 50% reduction if baseline 1.8-3.5 mmol/L (Table 10/Table 11)
#  HIGH risk:      goal <2.6 mmol/L or at least 50% reduction if baseline 2.6-5.2 mmol/L (Table 10/Table 11)
#  Section 4 text says a 50% reduction "should also be achieved" (AND), and Box 8 Patient C/D
#  gives "at least a 50% reduction" as the goal for untreated patients in those baseline ranges.
examples = [
    ("VERY HIGH", 1.8, 2.0, 1.7),
    ("HIGH", 2.6, 4.0, 2.3),
]
for label, goal, baseline, achieved in examples:
    pct = (baseline - achieved) / baseline * 100
    meets_absolute = achieved < goal
    meets_50pct = pct >= 50
    print(f"{label} baseline={baseline} achieved={achieved} goal=<{goal} reduction={pct:.1f}% "
          f"meets_absolute={meets_absolute} meets_50pct={meets_50pct} "
          f"OR_pass={meets_absolute or meets_50pct} AND_pass={meets_absolute and meets_50pct} "
          f"AND_target<={baseline/2:.2f}")

for label, goal, lo, hi in [("VERY HIGH", 1.8, 1.8, 3.5), ("HIGH", 2.6, 2.6, 5.2)]:
    bases = [round(lo + 0.01 * i, 2) for i in range(int(round((hi - lo) / 0.01)) + 1)]
    meets = sum(1 for b in bases if b / 2 < goal)
    print(f"{label} baselines {lo}-{hi} step0.01 n={len(bases)} "
          f"exactly50pct_meets_absolute={meets} max_after50={hi/2:.2f} goal={goal}")
'''

script2 = '''# Standalone check of the two cholesterol thresholds for automatic high-risk status.
# Section 3.3.1: TC >7.5 mmol/L (290 mg/dL) -> assessment not required, always at high risk.
# Table 4 (High-risk): markedly elevated single risk factor, cholesterol >8 mmol/L (>310 mg/dL).
sec3_threshold = 7.5
table4_threshold = 8.0
example_tc = 7.8
print(f"Section 3.3.1 threshold >{sec3_threshold} mmol/L (290 mg/dL)")
print(f"Table 4 threshold >{table4_threshold} mmol/L (310 mg/dL)")
print(f"example TC={example_tc} mmol/L automatic_high_by_Section3={example_tc > sec3_threshold} "
      f"markedly_elevated_by_Table4={example_tc > table4_threshold}")
print(f"disagreement interval=({sec3_threshold}, {table4_threshold}] mmol/L width={table4_threshold-sec3_threshold:.1f} mmol/L "
      f"(paper mg/dL values 290 to 310, difference={310-290} mg/dL)")
'''

script3 = '''# Standalone logic check of automatic-risk statements in Section 2.1 vs Table 4.
# Section 2.1 principle (1): type 1 or type 2 diabetes and chronic kidney disease (CKD, unqualified)
#   are automatically at very high or high risk; no risk estimation models are needed.
# Table 4: most other diabetes is high risk but some young people with type 1 diabetes may be
#   low or moderate risk; automatic CKD categories are only GFR <30 (very high) and 30-59 (high).
patients = [
    ("young type 1 diabetes, no complications/other factors stated", "type 1 diabetes"),
    ("CKD with GFR 75 mL/min/1.73 m2 (stage 1-2 range, not <60)", "CKD GFR 75"),
]
for label, kind in patients:
    if kind == "type 1 diabetes":
        sec21 = "automatically very high or high; no risk model needed"
        table4 = "may be low or moderate risk (young type 1 exception)"
    else:
        sec21 = "automatically very high or high; no risk model needed (CKD unqualified)"
        table4 = "no automatic category listed (only GFR <30 or 30-59 listed)"
    print(f"{label}: Section2.1 -> {sec21} | Table4 -> {table4} | conflict=True")
'''

out1 = run(script1)
out2 = run(script2)
out3 = run(script3)
print(out1); print(out2); print(out3)

submission = {
    "new_tickets": [
        {
            "violation_type": "math_derivation_error",
            "severity": "high",
            "title": "LDL-C goal is stated as '<goal> OR >=50% reduction' in Tables 10-11 but as 'also achieve >=50% reduction' in Section 4 text and Box 8",
            "headline": "The cholesterol target can be passed or failed depending on whether you read the table or the text",
            "summary": "Tables 10 and 11 define success for very-high-risk and high-risk patients as reaching an LDL-C below 1.8 or 2.6 mmol/L, or alternatively reducing LDL-C by at least 50% when the starting level is in a stated range. The Section 4 text instead says the 50% reduction should also be achieved, and Box 8 gives a 50% reduction as the goal for untreated patients in that range. Those are different pass/fail rules: for example a very-high-risk patient starting at 2.0 mmol/L who reaches 1.7 mmol/L passes the table wording but fails the text/Box 8 wording, which would require 1.0 mmol/L or below. A reader, clinician or audit cannot tell from the guideline which target was met.",
            "impact_tier": "major",
            "claim_ids": ["C2"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": quote(1965, 1967),
                    "location": "Section 4, Table 10 (Very high-risk LDL-C goal)",
                    "source_kind": "table"
                },
                {
                    "exact_quote": quote(1998, 1999),
                    "location": "Section 4 text following Table 10 (very-high-risk paragraph)",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(2016, 2018),
                    "location": "Section 4, Box 8 Patient C example",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(2039, 2042),
                    "location": "Section 4, Table 11 (very-high-risk recommendation)",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Table rule (OR): pass if achieved < goal OR reduction >=50%. Text/Box 8 rule (AND): pass only if achieved < goal AND reduction >=50%. Very-high example: baseline 2.0, achieved 1.7 gives a 15.0% reduction, so meets_absolute=True, meets_50pct=False, OR_pass=True, AND_pass=False, AND target <=1.00 mmol/L. High-risk example: baseline 4.0, achieved 2.3 gives 42.5%, OR_pass=True, AND_pass=False, AND target <=2.00. The OR wording is also logically redundant in the very-high range: enumerating baselines 1.8 to 3.5 in 0.01 steps (n=171), an exactly-50% reduction always lands at <=1.75 mmol/L, i.e. meets_absolute=171/171, so the 50% arm can never rescue a patient who fails the absolute arm (except the single high-risk endpoint baseline 5.2, where 50% lands exactly on 2.6, not <2.6; 260 of 261 grid points meet the absolute arm). Hence the tables' 'or' cannot be the intended operative rule if Box 8/text are operative; the two wordings give different targets (1.7 passes tables, fails text; text requires <=1.0).",
            "verification_script": script1,
            "verification_stdout": out1,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Automatic high-risk cholesterol threshold is >7.5 mmol/L in Section 3.3.1 but >8 mmol/L in Table 4",
            "headline": "One cholesterol cutoff for automatic high risk is 7.5 in the text and 8.0 in the risk table",
            "summary": "Section 3.3.1 says risk assessment is not required for people with total cholesterol above 7.5 mmol/L (290 mg/dL) because they are always at high risk. Table 4, which defines the risk categories used for the LDL-C goals, lists markedly elevated cholesterol above 8 mmol/L (310 mg/dL) as the high-risk example. A person with total cholesterol 7.8 mmol/L is therefore automatically high risk under the Section 3.3.1 sentence but does not meet the Table 4 cholesterol example and would fall back on a SCORE estimate under Table 4, potentially landing in a moderate or low category with a different LDL-C goal.",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": quote(1665),
                    "location": "Section 3.3.1 Total cholesterol",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(1666),
                    "location": "Section 3.3.1 Total cholesterol (following sentence)",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(1321),
                    "location": "Section 2.2, Table 4 (High-risk: markedly elevated single risk factors)",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Hardcoded thresholds: Section 3.3.1 automatic-high threshold >7.5 mmol/L (290 mg/dL); Table 4 markedly-elevated threshold >8 mmol/L (310 mg/dL). Example TC=7.8 mmol/L: 7.8>7.5 is True (automatic high risk, no assessment required) but 7.8>8 is False. Every TC in (7.5, 8] mmol/L, width 0.5 mmol/L (paper's rounded mg/dL values 290 to 310, difference 20 mg/dL), is classified differently by the two statements. The discrepancy is localized to that band and to patients not already captured by another automatic criterion (documented CVD, diabetes with complications, severe CKD, familial hypercholesterolaemia), so it does not overturn the general SCORE approach in Claim C1, but the exact cutoff in Table 4 is not reproducible from the guideline text.",
            "verification_script": script2,
            "verification_stdout": out2,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Section 2.1 says all diabetes and CKD are automatically high/very-high risk with no score needed, but Table 4 carves out young type 1 diabetes and limits CKD to GFR <60",
            "headline": "The text says diabetes and kidney disease never need a risk score, but the risk table gives exceptions",
            "summary": "The opening principles in Section 2.1 list type 1 or type 2 diabetes and chronic kidney disease without qualification and say such people are automatically at very high or high risk and need no risk estimation model. Table 4 is narrower: most other people with diabetes are high risk, but some young people with type 1 diabetes may be at low or moderate risk (which requires a score to establish), and the automatic kidney-disease categories are only severe CKD (GFR below 30) and moderate CKD (GFR 30-59). A young person with type 1 diabetes, or a person with earlier-stage CKD, is automatic high risk under the Section 2.1 principle but not under Table 4, leading to different risk categories and LDL-C goals.",
            "impact_tier": "minor",
            "claim_ids": ["C1"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": quote(1030),
                    "location": "Section 2.1 principle (1) list",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(1032, 1033),
                    "location": "Section 2.1 principle (1) list and following sentence",
                    "source_kind": "text"
                },
                {
                    "exact_quote": quote(1324, 1326),
                    "location": "Section 2.2, Table 4 (High-risk: diabetes bullet)",
                    "source_kind": "table"
                },
                {
                    "exact_quote": quote(1315),
                    "location": "Section 2.2, Table 4 (Very high-risk: severe CKD bullet)",
                    "source_kind": "table"
                },
                {
                    "exact_quote": quote(1327),
                    "location": "Section 2.2, Table 4 (High-risk: moderate CKD bullet)",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Encode the two stated rules for the same patients. Young type 1 diabetes with no stated complications: Section 2.1 rule (type 1 diabetes listed unqualified, 'automatically at very high or high total CV risk. No risk estimation models are needed') gives automatic high/very-high; Table 4 rule ('some young people with type 1 diabetes may be at low or moderate risk') gives possible low/moderate, which by Table 4 definitions requires a SCORE of <1% or >=1% to <5% fatal risk - i.e. a risk model is needed. CKD with GFR 75: Section 2.1 unqualified CKD gives automatic high/very-high; Table 4 lists automatic CKD only as GFR <30 (very high) and 30-59 (high), so GFR 75 has no automatic category and would be scored. Both patients therefore receive contradictory category assignments from the guideline's own principle and its defining table (Table 11 explicitly refers back to Section 2.2 definitions). Effect is localized to young type 1 diabetes without complications and to CKD with GFR >=60, hence minor rather than critical for Claim C1 overall.",
            "verification_script": script3,
            "verification_stdout": out3,
            "related_flag_ids": []
        }
    ],
    "clean_audit_summary": "Scope audit of SCORE risk estimation (Section 2, Tables 4-6), lipid analyses insofar as they set targets (Section 3), treatment targets (Section 4, Tables 10-11, Box 8) and the Section 12 summary found the three definitional inconsistencies ticketed above. Other checked material was internally consistent within rounding: cholesterol and triglyceride unit conversions in Sections 2-4 are within about 3% of standard factors (mostly <1.5%, using rounded clinical thresholds such as 1.8 mmol/L = 70 mg/dL); the non-HDL-C secondary targets equal the LDL-C goals plus 0.8 mmol/L at every risk level (1.8+0.8=2.6, 2.6+0.8=3.4, 3.0+0.8=3.8) and the apoB ordering (<80 very high, <100 high) is consistent in Section 4 text and its later restatement; the fatal-to-total multipliers (x3 men, x4 women, 5% fatal -> ~15% total in men) are arithmetically consistent and are explicitly caveated as variable and lower in older people; Box 3's treated-risk example (9% pre-treatment reduced by one-third = 6%) checks out; the country low-risk myocardial cutoffs (<225/100,000 men, <175/100,000 women) double exactly to the stated very-high-risk-country cutoffs (>=450 and >=350), with no country appearing on both low- and high-risk lists; Table 4 SCORE bands (<1, >=1 to <5, >=5 to <10, >=10) and Table 5 LDL-C columns are contiguous with no gaps, and Table 5 intervention intensity is monotone in both risk and LDL-C; the reduction-needed percentages in the starting-LDL-C chart track exact (starting-goal)/starting calculations to within a few percentage points (nearest-5 rounding); and Section 12 systematically lists only Class I/III recommendations, which explains its omission of the Class IIa low/moderate LDL-C goal (<3.0 mmol/L) rather than contradicting Table 11. The single forensics flag (sample drop 534,906 to 30, flg_cb1138c325af) is a false positive outside this scope: 534,906 is the size of a cited Mediterranean-diet meta-analysis in the references, and '030 subjects' is a truncated reading of '63 030 subjects' in an unrelated omega-3 meta-analysis in Section 7.7.2; there is no single analysis sample that drops.",
    "checks_performed": [
        "Recomputed every mmol/L to mg/dL conversion in Sections 2-4 (cholesterol factor 38.67, triglycerides 88.57): all within rounding to the nearest 5-10 mg/dL, largest deviation HDL-C 1.0/1.2 mmol/L labelled 40/48 mg/dL (+3.4%); no material conversion error.",
        "Checked Table 4 SCORE bands and Table 5 LDL-C columns for gaps/overlaps and monotonicity of intervention intensity by risk row and LDL-C column: contiguous, monotone, no unreachable-rule arithmetic error found.",
        "Cross-checked LDL-C goals across Section 4 text, Table 10, Table 11, Box 8 Patients A-F and Section 12: found OR (tables) vs ALSO/Box 8 (text) conflict for the >=50% reduction arm with worked baselines 2.0 and 4.0 mmol/L and an enumeration showing the OR arm is redundant in the very-high range (Ticket 1).",
        "Verified the >=50% upper bounds are 2x the absolute goals (high risk 5.2 = 2 x 2.6, with exact-50% landing on 2.6 not <2.6; very high 3.5 gives 1.75 < 1.8) and that the starting-LDL-C reduction chart matches (start-goal)/start percentages within nearest-5 rounding.",
        "Verified non-HDL-C = LDL-C goal + 0.8 mmol/L at all risk levels (2.6, 3.4, 3.8 mmol/L) and apoB <80/<100 mg/dL ordering in Section 4 and Section 12 diabetes repetitions: consistent.",
        "Checked fatal-to-total multipliers (x3 men, x4 women; 5% -> ~15% in men) and Box 3 example (6% treated = 9% pre-treatment less one-third): arithmetically consistent as stated, with the paper's own caveats about variability and older age noted.",
        "Checked country risk-chart cutoffs: double of <225/<175 per 100,000 equals >=450/>=350 as stated; no country listed as both low-risk-chart and high-risk-chart country.",
        "Compared automatic high/very-high criteria across Section 2.1 principles, Table 4, Table 6/Section 12 summary and Section 3.3.1: found the TC >7.5 vs >8 mmol/L threshold conflict (Ticket 2) and the unqualified diabetes/CKD principle vs Table 4 young-type-1 and GFR<60 exceptions (Ticket 3).",
        "Checked Section 12 'to do / not to do' summary against Tables 4, 9 and 11: Section 12 contains only Class I/III items, so omission of the Class IIa low/moderate LDL-C goal and IIa secondary targets is a systematic selection, not a contradiction; Class/Level for SCORE (I/C) and very-high/high LDL-C goals (I/B) match Sections 2 and 4.",
        "Triaged forensics flag flg_cb1138c325af (sample_drift 534,906 to 30): dismissed as false positive - the two numbers come from unrelated cited meta-analyses in different sections (references section describes 534,906 individuals; Section 7.7.2 reports '63 030 subjects', truncated by the parser to 030), with no shared analysis sample."
    ]
}

out_path = root / "analysis/pkt_56a7a3176620_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("wrote", out_path)
