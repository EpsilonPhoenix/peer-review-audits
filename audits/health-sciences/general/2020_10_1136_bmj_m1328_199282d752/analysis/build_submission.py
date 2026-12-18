import json, subprocess, sys, pathlib

root = pathlib.Path('/tmp/apr-swarm-work/paper_7b7e19401f99/data/papers/10_1136_bmj_m1328_199282d752')

script1 = '''# Numbers hardcoded from Table 1 and the Risk of bias section:
# Table 1 lists performance as "Not reported" for these four models.
not_reported_models = [
    "Caramelo et al18 - mortality model",
    "Lu et al19 - mortality model",
    "Shi et al37 - death or severe covid-19 model",
    "Wang et al42 - length of hospital stay model",
]
# Wang et al42 has a separate diagnostic model in Table 1 with a reported
# C index, so studies with no reported performance at all are the other three.
wang42_other_model_reported = True
if wang42_other_model_reported:
    studies_with_no_reported_performance = [
        m for m in not_reported_models if not m.startswith("Wang et al42")
    ]
else:
    studies_with_no_reported_performance = not_reported_models
print(f"models_with_performance_not_reported_in_table_1={len(not_reported_models)}")
print(f"studies_with_no_reported_performance={len(studies_with_no_reported_performance)}")
print(f"all_models_reported_performance_consistent={len(not_reported_models) == 0}")
'''

script2 = '''# Reference numbers hardcoded from the Risk of bias section.
# Nine models developed and externally validated in the same study:
nine = [7, 12, 25, 32, 42, 43, 51, 52, 59]
# Cited after "not representative of the target population":
nonrepresentative_cited = [7, 12, 25, 42, 59]
# Gozes et al52 and Fu et al51: unclear whether representative
unclear_whether_representative = [51, 52]
# Gong et al32 and Wang et al43: probably unbiased but small
probably_unbiased = [32, 43]
claimed_nonrepresentative = 6
print(f"nine_developed_and_externally_validated={len(nine)}")
print(f"nonrepresentative_refs_cited={len(nonrepresentative_cited)} {nonrepresentative_cited}")
print(f"unclear_whether_representative={len(unclear_whether_representative)} {unclear_whether_representative}")
print(f"probably_unbiased={len(probably_unbiased)} {probably_unbiased}")
print(f"partition_total_if_six_claimed={claimed_nonrepresentative + len(unclear_whether_representative) + len(probably_unbiased)}")
print(f"partition_total_with_cited_five={len(nonrepresentative_cited) + len(unclear_whether_representative) + len(probably_unbiased)}")
print(f"claimed_six_consistent={claimed_nonrepresentative == len(nonrepresentative_cited) and claimed_nonrepresentative + len(unclear_whether_representative) + len(probably_unbiased) == len(nine)}")
'''

# Table 2 rows hardcoded: (authors, Participants, Predictors, Outcome, Analysis)
script3 = '''from collections import Counter
# All 52 assessment rows from Table 2, hardcoded (authors, Participants, Predictors, Outcome, Analysis).
rows = [
    ("DeCaprio et al8", "High", "Low", "High", "High"),
    ("Feng et al10", "Low", "Unclear", "High", "High"),
    ("Lopez-Rincon et al35", "Unclear", "Low", "Low", "High"),
    ("Meng et al12", "High", "Low", "High", "High"),
    ("Song et al30", "High", "Unclear", "Low", "High"),
    ("Yu et al24", "Unclear", "Unclear", "Unclear", "High"),
    ("Martin et al41", "High", "High", "High", "High"),
    ("Sun et al40", "Low", "Low", "Unclear", "High"),
    ("Wang et al43", "Low", "Unclear", "Unclear", "High"),
    ("Wu et al45", "High", "Unclear", "Low", "High"),
    ("Zhou et al46", "Unclear", "Low", "High", "High"),
    ("Barstugan et al31", "Unclear", "Unclear", "Unclear", "High"),
    ("Chen et al26", "High", "Unclear", "Low", "High*"),
    ("Gozes et al25", "Unclear", "Unclear", "High", "High"),
    ("Jin et al11", "High", "Unclear", "Unclear", "High†"),
    ("Jin et al33", "High", "Unclear", "High", "High*"),
    ("Li et al34", "Low", "Unclear", "Low", "High"),
    ("Shan et al28", "Unclear", "Unclear", "High", "High†"),
    ("Shi et al36", "High", "Unclear", "Low", "High"),
    ("Wang et al29", "High", "Unclear", "Low", "High"),
    ("Xu et al27", "High", "Unclear", "High", "High"),
    ("Song et al23", "Unclear", "Unclear", "Low", "High"),
    ("Zheng et al38", "Unclear", "Unclear", "High", "High"),
    ("Abbas et al47", "High", "Unclear", "Unclear", "High"),
    ("Apostolopoulos et al48", "High", "Unclear", "High", "High"),
    ("Bukhari et al49", "Unclear", "Unclear", "Unclear", "High"),
    ("Chaganti et al50", "High", "Unclear", "Low", "Unclear"),
    ("Chowdhury et al39", "High", "Unclear", "Unclear", "High"),
    ("Fu et al51", "High", "Unclear", "Unclear", "High"),
    ("Gozes et al52", "High", "Unclear", "Unclear", "High"),
    ("Imran et al53", "High", "Unclear", "Unclear", "High*"),
    ("Li et al54", "Low", "Low", "Unclear", "High"),
    ("Li et al55", "High", "Unclear", "High", "High*"),
    ("Hassanien et al56", "Unclear", "Unclear", "Unclear", "High*"),
    ("Tang et al57", "Unclear", "Unclear", "High", "High"),
    ("Wang et al42", "Low", "Unclear", "Unclear", "High"),
    ("Zhang et al58", "High", "Unclear", "High", "High"),
    ("Zhou et al59", "High", "Unclear", "High", "High*"),
    ("Bai et al9", "Low", "Unclear", "Unclear", "High"),
    ("Caramelo et al18", "High", "High", "High", "High"),
    ("Gong et al32", "Low", "Unclear", "Unclear", "High"),
    ("Lu et al19", "Low", "Low", "Low", "High"),
    ("Qi et al20", "Unclear", "Low", "Low", "High"),
    ("Shi et al37", "High", "High", "High", "High"),
    ("Xie et al7", "Low", "Low", "Low", "High"),
    ("Yan et al21", "Low", "High", "Low", "High"),
    ("Yuan et al22", "Low", "High", "Low", "High"),
    ("Huang et al60", "Unclear", "Unclear", "Unclear", "High"),
    ("Pourhomayoun et al61", "Low", "Low", "Unclear", "High"),
    ("Sarkar et al44", "High", "High", "High", "High"),
    ("Wang et al42", "Low", "Low", "Low", "High"),
    ("Zeng et al62", "Low", "Low", "Low", "High"),
]
def clean(v):
    return v.rstrip("*\\u2020")
print(f"table2_assessment_rows={len(rows)}")
print(f"distinct_authors={len(set(r[0] for r in rows))}")
print(f"duplicate_author_rows={[a for a, c in Counter(r[0] for r in rows).items() if c > 1]}")
print(f"wang_et_al42_rows={[r for r in rows if r[0] == 'Wang et al42']}")
for idx, name in [(1, "participants"), (2, "predictors"), (3, "outcome"), (4, "analysis")]:
    counts = Counter(clean(r[idx]) for r in rows)
    print(f"{name}_row_counts={dict(sorted(counts.items()))}")
print(f"distinct_studies_with_high_analysis={len(set(r[0] for r in rows if clean(r[4]) == 'High'))}")
'''

def run(script):
    p = subprocess.run([sys.executable, '-c', script], capture_output=True, text=True)
    if p.returncode != 0:
        raise SystemExit(p.stderr)
    return p.stdout.strip()

s1, s2, s3 = run(script1), run(script2), run(script3)
print(s1); print('---'); print(s2); print('---'); print(s3)

# Verify exact quotes exist (normalized) before writing, quick local check
paper = (root/'parsed/paper.md').read_text()
tbl2raw = json.loads((root/'parsed/tables/tbl2.json').read_text())
def norm(x):
    return ' '.join(x.split())
paper_n = norm(paper)
tbl_corpus = tbl2raw['caption'] + '\n' + '\n'.join(' | '.join(r) for r in tbl2raw['rows'])
tbl_n = norm(tbl_corpus)
quotes = [
    "All models reported good to excellent predictive performance, but all were appraised to have high risk of bias",
    "Three studies did not report the predictive performance of the developed model",
    "Nine models were developed and externally validated in the same study (in an independent dataset, excluding random training test splits and temporal splits).7",
    "in six of these models, the datasets used for the external validation were not representative of the target population.7",
    "Gozes and colleagues52 and Fu and colleagues51 had satisfactory predictive performance on an external validation set, but it is unclear how the data for the external validation were collected, and whether they are representative.",
    "Gong and colleagues32 and Wang and colleagues43 obtained satisfactory discrimination on probably unbiased but small external validation datasets.",
]
for q in quotes:
    assert norm(q) in paper_n, q
for q in [
    "Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019",
    "Wang et al42 | Low | Unclear | Unclear | High",
    "Wang et al42 | Low | Low | Low | High",
]:
    assert norm(q) in tbl_n, q

submission = {
    "new_tickets": [
        {
            "violation_type": "other",
            "severity": "low",
            "title": "Discussion says every model reported performance, but some reported none",
            "headline": "Some reviewed models reported no predictive performance at all, despite a summary saying all did",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "summary": "In the Discussion the review states that all models reported good to excellent predictive performance. That universal statement conflicts with the review's own Risk of bias section, which says three studies did not report predictive performance, and with Table 1, which lists performance as not reported for four models (including a length-of-hospital-stay model from Wang et al42, whose other diagnostic model did report performance). The error is localized wording overstatement: it does not change the high-risk-of-bias ratings or the recommendation against clinical use, but the Discussion sentence should have said that models which reported performance generally looked good.",
            "anchors": [
                {
                    "exact_quote": "All models reported good to excellent predictive performance, but all were appraised to have high risk of bias",
                    "location": "Discussion",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Three studies did not report the predictive performance of the developed model",
                    "location": "Risk of bias section",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Universal claim 'all models reported performance' requires zero models/studies with missing performance. The Risk of bias section states three studies did not report performance, and Table 1 lists four models with performance 'Not reported' (Caramelo et al18, Lu et al19, Shi et al37, and the Wang et al42 length-of-hospital-stay model; Wang et al42 is not counted among the three wholly non-reporting studies because its separate diagnostic model did report performance). Three studies (four models) is greater than zero, so the universal Discussion statement is false as written.",
            "verification_script": script1,
            "verification_stdout": s1,
            "related_flag_ids": []
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "External validation count says six models, but only five are cited and accounted for",
            "headline": "A count of six unrepresentative external validations does not match the five studies listed",
            "impact_tier": "minor",
            "claim_ids": ["C3", "C5"],
            "direction": "weakens",
            "summary": "The Risk of bias section says nine models were developed and externally validated in the same study, then says six of these had unrepresentative external-validation datasets. Only five references are cited for that six, and the following sentences account for the rest of the nine as two with unclear representativeness (Gozes et al52 and Fu et al51) and two with probably unbiased but small datasets (Gong et al32 and Wang et al43). Five cited plus two plus two equals the stated total of nine; six plus two plus two would equal ten. This is a small counting slip in one sentence and does not affect the broader conclusion that external validation was scarce and often unrepresentative.",
            "anchors": [
                {
                    "exact_quote": "Nine models were developed and externally validated in the same study (in an independent dataset, excluding random training test splits and temporal splits).7",
                    "location": "Risk of bias section",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "in six of these models, the datasets used for the external validation were not representative of the target population.7",
                    "location": "Risk of bias section",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Gozes and colleagues52 and Fu and colleagues51 had satisfactory predictive performance on an external validation set, but it is unclear how the data for the external validation were collected, and whether they are representative.",
                    "location": "Risk of bias section",
                    "source_kind": "text"
                },
                {
                    "exact_quote": "Gong and colleagues32 and Wang and colleagues43 obtained satisfactory discrimination on probably unbiased but small external validation datasets.",
                    "location": "Risk of bias section",
                    "source_kind": "text"
                }
            ],
            "math_or_logic_trace": "Nine models are listed: references 7, 12, 25, 32, 42, 43, 51, 52, 59. The unrepresentative sentence cites only five references (7, 12, 25, 42, 59), not six. The next sentences classify references 51 and 52 as unclear whether representative (2) and references 32 and 43 as probably unbiased (2). With the cited five, 5 + 2 + 2 = 9, matching the total. With the claimed six, 6 + 2 + 2 = 10, exceeding the stated nine.",
            "verification_script": script2,
            "verification_stdout": s2,
            "related_flag_ids": []
        },
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "Risk-of-bias table has 52 rows for a stated 51 studies, with one study rated twice differently",
            "headline": "The risk-of-bias table lists one study twice, making its row count differ from the stated number of studies",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "summary": "Table 2 is described as covering 51 studies, but it contains 52 assessment rows. Wang et al42 appears twice, once in the diagnostic imaging group and once in the prognosis group, with different Predictor ratings (Unclear versus Low) and different Outcome ratings (Unclear versus Low). Because the text gives domain counts out of 51 studies, a reader counting table rows gets 52 rather than 51 and cannot tell from the table alone which Wang et al42 rating belongs in study-level totals. The quoted High counts in the text (24 for Participants, 6 for Predictors, and 18 for Outcome) still match both the row counts and the distinct-study counts, and every distinct study still has at least one High domain, so the overall high-risk conclusion is unchanged.",
            "anchors": [
                {
                    "exact_quote": "Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019",
                    "location": "Table 2 caption",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "Wang et al42 | Low | Unclear | Unclear | High",
                    "location": "Table 2, Diagnostic imaging row for Wang et al42",
                    "source_kind": "table"
                },
                {
                    "exact_quote": "Wang et al42 | Low | Low | Low | High",
                    "location": "Table 2, Prognosis row for Wang et al42",
                    "source_kind": "table"
                }
            ],
            "math_or_logic_trace": "Counting the assessment rows in Table 2 gives 52 rows but only 51 distinct author labels. The sole duplicate is Wang et al42, rated Predictors Unclear and Outcome Unclear in its diagnostic imaging row, but Predictors Low and Outcome Low in its prognosis row. Row counts are Participants High 24, Predictors High 6, Outcome High 18, and Analysis High 51 rows. At distinct-study level the Analysis High count is 50, which matches the text statement that all but one study (Chaganti et al50) were High for Analysis. The table therefore mixes a 52-row presentation with 51-study denominators without explaining the duplicate.",
            "verification_script": script3,
            "verification_stdout": s3,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Recounted Table 2 domain ratings and compared them with the Risk of bias text: Participants High 24 and Unclear 13, Predictors High 6, Outcome High 18, and Analysis High for all but one distinct study all match the text; the 52-row versus 51-study presentation issue is ticketed separately.",
        "Checked Table 1 overall PROBAST ratings: all 66 model rows are rated High, consistent with every distinct study having at least one High domain in Table 2.",
        "Checked the calibration statement in the Risk of bias section: the five cited studies match the stated count of five, and Table 1 shows calibration slopes or a calibration plot only for a subset, supporting the statement that calibration was rarely assessed.",
        "Checked external validation scarcity: the nine developed-and-externally-validated references listed in the Risk of bias section match the stated nine, and adding the two separate small validation studies discussed there gives the eleven references listed in the Discussion.",
        "Checked the deterministic sample-size flag in the Risk of bias section and dismissed it as a false positive: the 27-participant external validation (for an earlier avian influenza H7N9 pneumonia model) and the 78-participant external validation (for an existing lung CT severity score) are two different studies, not a within-study drop from 78 to 27.",
        "Checked censoring and overfitting statements in the Risk of bias section and Box 2 against Table 1 and Table 2: exclusion of patients still in follow-up, use of Cox or competing-risk methods in only three studies, small samples, and High Analysis ratings for all but one distinct study are internally consistent with the review's high-risk appraisal.",
        "Checked Discussion statements against Table 1 and the Risk of bias section, which uncovered the universal performance-reporting statement ticketed above."
    ]
}

out = root/'analysis/pkt_1173ceea932e_submission.json'
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print(f"wrote {out}")
