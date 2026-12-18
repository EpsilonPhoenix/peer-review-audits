import json, subprocess, pathlib, sys
root = pathlib.Path(__file__).resolve().parent.parent
paper = (root / "parsed/paper.md").read_text(encoding="utf-8")

def script_and_stdout(name):
    p = root / "analysis" / name
    code = p.read_text(encoding="utf-8")
    out = subprocess.run([sys.executable, str(p)], capture_output=True, text=True, check=True)
    return code, out.stdout.strip()

def anchor(quote, location):
    # verifier normalizes whitespace/punctuation; also assert rough presence
    norm_paper = " ".join(paper.split())
    norm_q = " ".join(quote.split())
    assert norm_q in norm_paper, f"anchor not found: {quote[:80]}"
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

code1, out1 = script_and_stdout("check_cochrane.py")
code2, out2 = script_and_stdout("check_seas.py")
code3, out3 = script_and_stdout("check_diabetes.py")

tickets = [
    {
        "violation_type": "citation_misrepresentation",
        "severity": "low",
        "title": "Cochrane primary-prevention percentages are misstated for cardiovascular events",
        "headline": "The guideline overstates the proven heart benefit of statins for people without heart disease by mixing up two results.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            anchor("The analysis included 19 studies with different", "Section 6.1.2, paragraph on the 2013 Cochrane primary-prevention review"),
            anchor("In this analysis, all-cause mortality was reduced by 14%, CVD events by 27%, fatal and non-fatal coronary events by 27% and stroke by 22% per 1 mmol/L (40 mg/dL) LDL-C reduction.", "Section 6.1.2, paragraph on the 2013 Cochrane primary-prevention review"),
        ],
        "summary": "Section 6.1.2 reports the 2013 Cochrane review of statins for primary prevention as 19 studies, with CVD events and coronary events both reduced by 27% per 1 mmol/L LDL-C lowering. The cited review (Taylor et al. 2013, guideline reference 200) actually included 18 randomised trials in 19 arms, and its pooled results were RR 0.75 for combined fatal and non-fatal CVD events (a 25% reduction) and RR 0.73 for combined fatal and non-fatal coronary events (a 27% reduction), with stroke RR 0.78 (22%). By repeating the 27% coronary figure for CVD events, the guideline overstates the CVD benefit by 2 percentage points and presents pooled overall effects as if they were estimated per 1 mmol/L, although the Cochrane abstract reports overall pooled effects rather than a per-mmol regression. This does not overturn the separate Cholesterol Treatment Trialists per-mmol results, which are correctly quoted, so the impact is minor.",
        "math_or_logic_trace": "Paper: CVD 27% and coronary 27% (identical). Source: CVD RR 0.75 -> (1-0.75)*100 = 25%; coronary RR 0.73 -> 27%; stroke RR 0.78 -> 22%. Difference for CVD = 27-25 = 2 percentage points. Study count: paper 19 studies vs source 18 trials (19 arms). The verification script hardcodes both sets of numbers and prints the comparison.",
        "verification_script": code1,
        "verification_stdout": out1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "SEAS trial is presented as showing a cardiovascular benefit despite a neutral primary outcome",
        "headline": "One key ezetimibe trial did not meet its main goal, but the guideline presents it as a positive heart trial without saying so.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "anchors": [
            anchor("The efficacy of ezetimibe in association with simvastatin has been addressed in subjects with aortic stenosis in the Simvastatin and Ezetimibe in Aortic Stenosis (SEAS) study", "Section 6.3.2 Efficacy in clinical studies, ezetimibe"),
            anchor("In both the SEAS and SHARP trials, a reduction in CV events was demonstrated in the", "Section 6.3.2 Efficacy in clinical studies, ezetimibe"),
        ],
        "summary": "Section 6.3.2 states that in both SEAS and SHARP a reduction in cardiovascular events was demonstrated with simvastatin-ezetimibe versus placebo, and uses this together with IMPROVE-IT to support ezetimibe as second-line therapy. In SEAS (guideline reference 243), the primary composite outcome was not reduced: 35.3% on simvastatin-ezetimibe versus 38.2% on placebo, HR 0.96, 95% CI 0.83 to 1.12, P=0.59. The only positive SEAS result was a secondary ischaemic-events endpoint (HR 0.78, P=0.02), largely driven by fewer coronary bypass operations, while aortic-valve events were unchanged. SHARP, by contrast, did reduce its key prespecified major atherosclerotic outcome (RR 0.83, P=0.0021). Lumping SEAS with SHARP as demonstrating a CV-event reduction, without noting that the SEAS primary outcome was neutral, overstates the pre-IMPROVE-IT outcomes evidence for ezetimibe. IMPROVE-IT itself remains positive, so the Table 16 ezetimibe recommendation is not overturned, but this supporting evidence is distorted.",
        "math_or_logic_trace": "SEAS primary: HR 0.96 (4% relative reduction), 95% CI 0.83-1.12 includes 1, P=0.59 >= 0.05, so not significant. SHARP key outcome: RR 0.83, P=0.0021 < 0.05, significant. The script hardcodes these trial values and prints that the SEAS primary is neutral while the SHARP key outcome is positive.",
        "verification_script": code2,
        "verification_stdout": out2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "math_derivation_error",
        "severity": "low",
        "title": "Statin diabetes harm numbers do not add up: absolute risk and number needed to harm disagree by twofold",
        "headline": "The stated extra diabetes risk from statins is half the size implied by the guideline's own harm number.",
        "impact_tier": "minor",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "anchors": [
            anchor("meta-analysis including 91 140 subjects, the relative risk was increased", "Section 6.1.3 Adverse effects of statins, Diabetes paragraph"),
            anchor("by 9% relative to placebo. The absolute risk was increased by 0.2%.", "Section 6.1.3 Adverse effects of statins, Diabetes paragraph"),
            anchor("case of diabetes was estimated at 255 over 4 years.", "Section 6.1.3 Adverse effects of statins, Diabetes paragraph"),
        ],
        "summary": "Section 6.1.3 summarises the Sattar et al. meta-analysis (guideline reference 225) as a 9% relative increase in diabetes, an absolute risk increase of 0.2%, and a number needed to cause one case of diabetes of 255 over 4 years. These cannot all describe the same effect over the same period: an absolute increase of 0.2% implies 1/0.002 = 500 people treated for one extra case, not 255; conversely a number needed to harm of 255 implies an absolute increase of 1/255 = 0.392%, about twice 0.2%. In the source meta-analysis (91,140 participants, OR 1.09), the 255 figure is the reported one and corresponds to roughly a 0.4 percentage-point absolute excess over 4 years (2,226 versus 2,052 diabetes cases). The guideline therefore understates the absolute diabetes excess by about half in the same passage where it gives the correct number needed to harm. The overall judgement that cardiovascular benefit outweighs this harm in high-risk patients is unchanged, so this is a minor numerical inconsistency in the safety discussion.",
        "math_or_logic_trace": "NNH = 1 / absolute risk difference. Paper absolute 0.2% = 0.002 -> NNH = 500, not 255. Paper NNH 255 -> absolute difference = 1/255 = 0.392%. Ratio 0.392/0.2 = 1.96x. With RR 1.09, the 0.2% version implies a 2.22% control risk while the NNH-255 version implies 4.36%. The script hardcodes the paper numbers and prints each implication.",
        "verification_script": code3,
        "verification_stdout": out3,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Checked Section 6.1.2 Cholesterol Treatment Trialists per-1-mmol/L figures (10% all-cause mortality, 20% coronary death, 23% major coronary events, 17% stroke; >170,000 participants, 26 trials) against the cited CTT 2010 analysis and found them consistent.",
        "Checked the 2013 Cochrane primary-prevention review numbers in Section 6.1.2 against the cited review abstract (18 trials/19 arms, CVD RR 0.75, coronary RR 0.73, stroke RR 0.78) with a standalone script; found the CVD percentage repetition and study count misstatements reported in ticket 1.",
        "Checked IMPROVE-IT numbers in Section 6.3.2 (18,144 randomised, 32.7% vs 34.7% Kaplan-Meier primary-endpoint rates at 7 years, HR 0.936, P=0.016, LDL-C 1.4 vs 1.8 mmol/L, no excess muscle/hepatic/cancer harms) against the trial abstract; the percentages are Kaplan-Meier estimates at 7 years (median follow-up 6 years), so the 5,314-event total and 170-event difference are not a simple crude-percentage multiplication error and no ticket was opened for this.",
        "Checked SEAS and SHARP statements in Section 6.3.2 against the SEAS primary-outcome result (HR 0.96, P=0.59) and SHARP key outcome (RR 0.83, P=0.0021) with a standalone script; found the SEAS spin reported in ticket 2.",
        "Checked statin diabetes safety numbers in Section 6.1.3 (91,140 subjects, +9% relative risk, 0.2% absolute, number needed to harm 255 over 4 years) for internal arithmetic consistency with a standalone script; found the twofold inconsistency reported in ticket 3.",
        "Checked PCSK9 efficacy claims in Sections 6.4.1-6.4.2 and 6.6.3 (50-70% LDL-C lowering, about 60% in mechanism section, preliminary/outcomes-limited wording, Table 16 Class IIb Level C) and found the cautious grading appropriate for short lipid trials without completed outcomes trials at writing; no ticket opened.",
        "Checked Table 15 statin-interaction lists and Table 16 recommendation classes/levels (statin I/A, ezetimibe combination IIa/B, PCSK9 IIb/C) against Sections 6.1.4, 6.3.2, 6.4.2 and 6.6.3 and the Section 12 summary; classes and levels are internally consistent.",
        "Triaged forensics flag flg_cb1138c325af (sample-size drop 534,906 to 30): the two numbers come from unrelated cited studies in different sections of this narrative guideline, not from one analysis sample, so it is a false-positive parser artifact specific to a review with no original dataset; no sample-size-drift ticket opened.",
        "Checked other Section 6 numerical claims (ezetimibe monotherapy 15-22% and incremental 15-20%, bile-acid sequestrant 18-25% LDL-C lowering at top dose, rhabdomyolysis 1-3 per 100,000 patient-years, ALT elevation 0.5-2.0%) for gross internal inconsistency and found no verifiable contradiction warranting a ticket.",
    ],
}

out_path = root / "analysis/pkt_b7316871b55e_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out_path} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:60], "| stdout lines:", len(t["verification_stdout"].splitlines()))
