import json, pathlib

paper = pathlib.Path("parsed/paper.md").read_text()

def anchor(quote, location):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

teaching_script = """# Standalone check: teaching counts hardcoded from the paper.
# Source 1 (Results overview, articles/innovations summary): teaching about AI /
#   AI-augmented instruction = 34 (17.8%), IDs A8-A41.
# Source 2 (Teaching about AI section): "thirty-three articles", subgroups
#   12 learning tool, 11 curriculum, 3 personalized, 5 simulation, 2 competencies.
# Source 3 (Figure 2f, Teaching and Instruction n=34): AI Curricula n=12,
#   AI Competencies n=2, Learning Tools n=14, Personalized Learning n=3, Simulation n=3.
overview_teaching_count = 34
range_inclusive_count = 41 - 8 + 1  # A8-A41
text_section_count = 33
text_subgroups = {"learning tool": 12, "curriculum development": 11,
                  "personalized education": 3, "simulation": 5, "competencies": 2}
figure_2f_subgroups = {"learning tools": 14, "AI curricula": 12,
                       "personalized learning": 3, "simulation": 3, "AI competencies": 2}
print(f"overview_teaching_count = {overview_teaching_count}")
print(f"A8_A41_inclusive_count (41-8+1) = {range_inclusive_count}")
print(f"text_section_count = {text_section_count}")
print(f"text_subgroup_sum (12+11+3+5+2) = {sum(text_subgroups.values())}")
print(f"figure_2f_subgroup_sum (14+12+3+3+2) = {sum(figure_2f_subgroups.values())}")
print(f"text_section_minus_overview = {text_section_count - overview_teaching_count}")
print(f"learning_tools_text_minus_figure (12-14) = {text_subgroups['learning tool'] - figure_2f_subgroups['learning tools']}")
print(f"curricula_text_minus_figure (11-12) = {text_subgroups['curriculum development'] - figure_2f_subgroups['AI curricula']}")
print(f"simulation_text_minus_figure (5-3) = {text_subgroups['simulation'] - figure_2f_subgroups['simulation']}")
assert range_inclusive_count == overview_teaching_count == 34
assert sum(text_subgroups.values()) == text_section_count == 33
assert sum(figure_2f_subgroups.values()) == 34
assert text_subgroups != figure_2f_subgroups
print("RESULT: text says 33 and sums to 33; overview/range/Figure 2f say 34; text and Figure 2f subgroups differ.")
"""

clinical_script = """# Standalone check: clinical-reasoning sub-group counts hardcoded from the paper.
# Source 1 (AI to teach and assess clinical reasoning section):
#   8 studies on virtual patient simulators / intelligent tutoring systems
#     (A92, A95-A98, A101-A102, A104),
#   3 studies applying ML to clinical reasoning in written notes (A93-A94, A99),
#   2 final other studies (A100 and A103).
# Source 2 (Figure 2f, Clinical Reasoning n=13):
#   Virtual Patient Simulators & Intelligent Tutoring Systems n=11,
#   Written Notes n=2, with no third group shown.
text_vps_its = 8
text_written_notes = 3
text_other = 2
figure_vps_its = 11
figure_written_notes = 2
print(f"text_sum (8+3+2) = {text_vps_its + text_written_notes + text_other}")
print(f"figure_sum (11+2) = {figure_vps_its + figure_written_notes}")
print(f"vps_its_figure_minus_text (11-8) = {figure_vps_its - text_vps_its}")
print(f"written_notes_figure_minus_text (2-3) = {figure_written_notes - text_written_notes}")
print(f"text_other_studies_with_no_figure_group = {text_other}")
assert text_vps_its + text_written_notes + text_other == 13
assert figure_vps_its + figure_written_notes == 13
assert (figure_vps_its, figure_written_notes) != (text_vps_its, text_written_notes)
print("RESULT: both presentations total 13, but allocate studies incompatibly (8/3/2 in text vs 11/2 in Figure 2f).")
"""

rounding_script = """# Standalone check: two reported percentages, hardcoded from the paper.
# Admissions: seven (3.6%) of the 191 articles/innovations (Results overview).
# Surgery specialty: surgery n=24, 8.7% of the 278 included publications (Results overview).
# All other percentages in those paragraphs use rounding to 1 decimal place.
rows = [
    ("admissions/selection share of 191", 7, 191, 3.6),
    ("surgery specialty share of 278", 24, 278, 8.7),
]
for label, n, denom, reported in rows:
    pct = 100 * n / denom
    rounded = round(pct, 1)
    print(f"{label}: {n}/{denom} = {pct:.4f}% -> rounded to 1dp = {rounded}%, reported = {reported}%, match = {rounded == reported}")
assert round(100 * 7 / 191, 1) == 3.7 != 3.6
assert round(100 * 24 / 278, 1) == 8.6 != 8.7
print("RESULT: 7/191 rounds to 3.7% not 3.6%; 24/278 rounds to 8.6% not 8.7%.")
"""

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "medium",
            "title": "Teaching category total and breakdown disagree with each other and with Figure 2f",
            "headline": "The teaching group is counted as 34 articles in one place and 33 in another, and its sub-counts also differ from the figure",
            "impact_tier": "major",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "The overview counts teaching about AI / AI-augmented instruction as 34 of the 191 articles (A8-A41), "
                "and the A8-A41 range itself contains 34 articles. The dedicated teaching section instead says thirty-three articles, "
                "and its five sub-groups (12 learning tool, 11 curriculum development, 3 personalized education, 5 simulation, "
                "2 competencies) also add up to 33, leaving one article unaccounted for. Figure 2f gives yet another breakdown "
                "that does add to 34 (14 learning tools, 12 AI curricula, 3 personalized learning, 3 simulation, 2 AI competencies), "
                "so the text and the figure cannot both describe the same classification. The overall teaching total of 34 and its "
                "rank among the seven focus areas are not overturned, but readers cannot tell which sub-group counts are correct."
            ),
            "anchors": [
                anchor("admissions and selection (A1–A7), 34 (17.8%) focused on",
                       "Results - Articles and innovations included in the review"),
                anchor("teaching about AI or AI-augmented instruction (A8–A41), 50",
                       "Results - Articles and innovations included in the review"),
                anchor("A total of thirty–three articles addressed teaching about or",
                       "Results - Teaching about AI and AI-augmented instruction"),
                anchor("instruction with AI (A8–41). Of these, 12 focused on AI as a",
                       "Results - Teaching about AI and AI-augmented instruction"),
                anchor("learning tool, 11 on curriculum development, three on AI",
                       "Results - Teaching about AI and AI-augmented instruction"),
                anchor("use for personalized education, five on the use of AI in medical simulation, and two on AI educational competencies.",
                       "Results - Teaching about AI and AI-augmented instruction"),
                anchor("Figure 2. Infographic summarising results.",
                       "Results - Articles and innovations included in the review (Figure 2, panel f)"),
            ],
            "math_or_logic_trace": (
                "Inclusive range A8-A41 = 41-8+1 = 34, matching the overview count of 34 and its figure total. "
                "The teaching section states 33, and its subgroups sum to 12+11+3+5+2 = 33, not 34. "
                "Figure 2f subgroups (14 learning tools + 12 curricula + 3 personalized + 3 simulation + 2 competencies) sum to 34 "
                "but differ from the text subgroups (learning tools 14 vs 12, curricula 12 vs 11, simulation 3 vs 5). "
                "At least one presentation therefore omits or misclassifies at least one teaching article."
            ),
            "verification_script": teaching_script,
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "Clinical reasoning sub-group counts in Figure 2f contradict the study lists in the text",
            "headline": "The summary figure puts 11 clinical reasoning studies in virtual patients/tutoring and 2 in written notes, but the text lists 8 and 3 plus 2 others",
            "impact_tier": "major",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "The text describes 13 clinical reasoning articles in three groups: 8 studies on virtual patient simulators / "
                "intelligent tutoring systems (A92, A95-A98, A101-A102, A104), 3 studies applying machine learning to clinical "
                "reasoning in written notes (A93-A94, A99), and a final 2 studies on other approaches. Figure 2f instead labels "
                "virtual patient simulators and intelligent tutoring as n=11 and written notes as n=2, with no third group. "
                "That also sums to 13, but it allocates three studies differently and gives the two final studies nowhere to go "
                "under the figure labels. The category total of 13 is consistent, but the two incompatible sub-classifications "
                "cannot both be correct."
            ),
            "anchors": [
                anchor("used AI to teach or assess clinical reasoning (A92–A104),",
                       "Results - Articles and innovations included in the review"),
                anchor("studies focused on the fusion of AI-powered VPSs and",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("intelligent tutoring systems (ITSs) (A92, A95–A98, A101–",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("A102, A104). VPSs simulate authentic patient interactions,",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("Further exploration into AI’s utility is found in three",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("studies that apply ML to analyze clinical reasoning in written notes (A93–A94, A99). These studies assessed different",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("The final two studies in this area highlighted AI’s",
                       "Results - AI to teach and assess clinical reasoning"),
                anchor("Figure 2. Infographic summarising results.",
                       "Results - Articles and innovations included in the review (Figure 2, panel f)"),
            ],
            "math_or_logic_trace": (
                "Text partition: 8 virtual-patient/tutoring studies (IDs A92, A95, A96, A97, A98, A101, A102, A104) + "
                "3 written-notes studies (A93, A94, A99) + 2 other studies (A100, A103) = 13. "
                "Figure 2f partition: 11 virtual-patient/tutoring + 2 written notes = 13, with no other group. "
                "The totals agree (13) but the sub-group allocations differ by 3 studies for virtual patients/tutoring "
                "(11 vs 8) and by 1 for written notes (2 vs 3), so both classifications cannot be true at once."
            ),
            "verification_script": clinical_script,
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Two percentages in the thematic counts are rounded incorrectly",
            "headline": "Admissions are 3.7% not 3.6%, and surgery is 8.6% not 8.7%, when rounded the usual way used elsewhere in the paper",
            "impact_tier": "minor",
            "claim_ids": ["C4"],
            "direction": "weakens",
            "summary": (
                "Within the 191 articles/innovations, the 7 admissions/selection articles are 7/191 = 3.66%, which rounds to "
                "3.7%, not the reported 3.6%. Among all 278 included publications, the 24 surgery publications are "
                "24/278 = 8.63%, which rounds to 8.6%, not the reported 8.7%. The other percentages in the same paragraphs "
                "follow standard rounding to one decimal place, so these two values are inconsistent with the paper's own "
                "rounding elsewhere. Each error is only 0.1 percentage point and does not change any ranking."
            ),
            "anchors": [
                anchor("Supplementary Table 2, facilitating cross-reference throughout this review. Of these studies, seven (3.6%) used AI for",
                       "Results - Articles and innovations included in the review"),
                anchor("surgery (n 1⁄4 24, 8.7%) were the most common clinical specialties",
                       "Results - Overview (specialty distribution, Figure 2e)"),
            ],
            "math_or_logic_trace": (
                "Admissions: 100*7/191 = 3.6649%, which rounds to 3.7% at one decimal place, not 3.6%. "
                "Surgery: 100*24/278 = 8.6331%, which rounds to 8.6% at one decimal place, not 8.7%. "
                "Neighbouring percentages confirm the intended denominators and rounding: e.g. 34/191=17.8%, 50/191=26.2%, "
                "31/278=11.2% and 157/278=56.5% all match standard one-decimal rounding."
            ),
            "verification_script": rounding_script,
        },
    ],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recalculated every focus-area count and percentage for the 191 articles/innovations (admissions 7, teaching 34, assessment 50, clinical reasoning 13, log automation 4, knowledge/attitudes 51, LLM exams 32) and the inclusive ID ranges A1-A7 to A160-A191; the seven counts sum to 191 and all ranges are contiguous and non-overlapping.",
        "Recalculated the technology and SAMR partitions against 191: general concept 65 + data mining 4 + traditional ML 41 + deep learning 81 = 191; NLP 78 used versus 113 not used; SAMR 36 substitution + 34 augmentation + 10 modification + 11 redefinition + 100 not applicable = 191, with percentages checked.",
        "Checked internal sub-breakdowns against their ID lists: assessment (21 psychomotor + 15 narrative text + 10 clinical skills + 3 MCQ generation + 1 predictive analytics = 50), LLM exams (29 multiple choice + 3 short answer/essay = 32), admissions (A1-A7 all described) and log automation (A105-A108 all described) match; the teaching and clinical-reasoning breakdowns do not, as reported in the tickets.",
        "Visually checked Figure 2e-j against the text: the 89 articles + 68 perspectives with no specialty specified sum to the text total of 157 of 278, the specialty bar totals are consistent with that remainder, and the Figure 2g/h/i/j method, NLP, SAMR and use-case counts match the text (use cases sum to 125 and are presented as a spectrum, not as a partition of 191); Figure 2f teaching and clinical-reasoning sub-group labels contradict the text, as reported.",
        "Checked specialty percentages against the 278-publication denominator, confirmed the two rounding mismatches reported in the rounding ticket, reviewed the deterministic forensics summary (0 flags) and confirmed there are no local replication files or supplementary study-level tables with which to re-derive the charting beyond the text and Figure 2.",
    ],
}

out = pathlib.Path("analysis/pkt_ca9c3e8fed21_submission.json")
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n")
print("wrote", out)
for t in submission["new_tickets"]:
    print(t["title"])
