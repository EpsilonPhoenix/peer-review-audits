import json, subprocess, sys, pathlib

root = pathlib.Path('/tmp/apr-swarm-work/paper_7b7e19401f99/data/papers/10_1136_bmj_m1328_199282d752')
tbl2 = json.loads((root / 'parsed/tables/tbl2.json').read_text())
rows = [tuple(r) for r in tbl2['rows'] if r[1].strip()]
assert len(rows) == 52, len(rows)
assert len(set(r[0] for r in rows)) == 51

code = '''from collections import Counter
# Hardcoded Table 2 assessment rows (Authors, Participants, Predictors, Outcome, Analysis),
# transcribed from Table 2 of the paper. Footnote symbols * and dagger are stripped for counting.
rows = __ROWS__
def clean(v):
    return v.rstrip("*\\u2020")
domains = ["participants", "predictors", "outcome", "analysis"]
print(f"table2_rows={len(rows)}")
print(f"distinct_studies={len(set(r[0] for r in rows))}")
print(f"duplicate_studies={[a for a, c in Counter(r[0] for r in rows).items() if c > 1]}")
distinct_high = {}
for idx, name in enumerate(domains, start=1):
    row_high = sum(1 for r in rows if clean(r[idx]) == "High")
    distinct_high[name] = len(set(r[0] for r in rows if clean(r[idx]) == "High"))
    print(f"{name}_high_rows={row_high} distinct_studies_with_any_high={distinct_high[name]}")
wang = [r for r in rows if r[0] == "Wang et al42"]
print(f"wang_et_al42_table2_rows={wang}")
print(f"wang_differing_domains_any_high={any(clean(r[2]) == 'High' or clean(r[3]) == 'High' for r in wang)}")
# Hardcoded Table 1 entries for Wang et al42: (setting/outcome, predictors in final model)
wang_table1 = [
    ("inpatients with suspected covid-19; covid-19", "Not applicable"),
    ("inpatients with confirmed covid-19; length of hospital stay", "Age and CT features"),
]
print(f"wang_et_al42_table1_models={wang_table1}")
print(f"wang_table1_models_distinct={len(set(wang_table1)) == len(wang_table1)}")
expected_distinct_high = {"participants": 24, "predictors": 6, "outcome": 18, "analysis": 50}
print(f"text_distinct_high_counts_match={distinct_high == expected_distinct_high}")
'''
code = code.replace('__ROWS__', repr(rows))

proc = subprocess.run([sys.executable, '-c', code], capture_output=True, text=True)
if proc.returncode != 0:
    raise SystemExit(proc.stderr)
stdout = proc.stdout.strip()
print(stdout)
assert 'table2_rows=52' in stdout
assert 'distinct_studies=51' in stdout
assert "participants_high_rows=24 distinct_studies_with_any_high=24" in stdout
assert "predictors_high_rows=6 distinct_studies_with_any_high=6" in stdout
assert "outcome_high_rows=18 distinct_studies_with_any_high=18" in stdout
assert "analysis_high_rows=51 distinct_studies_with_any_high=50" in stdout
assert 'text_distinct_high_counts_match=True' in stdout

command = "python3 - <<'PY'\n" + code + "\nPY"

# Verify anchors verbatim (whitespace-normalized) in paper.md
paper = (root / 'parsed/paper.md').read_text()
def norm(x):
    return ' '.join(x.split())
paper_n = norm(paper)
anchors = [
    {"exact_quote": "Wang et al42; data from China, inpatients with suspected covid-19; covid-19",
     "location": "Table 1, diagnostic model by Wang et al42", "source_kind": "table"},
    {"exact_quote": "Wang et al42; data from China, inpatients with confirmed covid-19; length of hospital stay",
     "location": "Table 1, prognostic model by Wang et al42", "source_kind": "table"},
    {"exact_quote": "covid-19 | Not applicable | 709 (560)",
     "location": "Table 1, Wang et al42 diagnostic model row (predictors and development sample size)", "source_kind": "table"},
    {"exact_quote": "length of hospital stay | Age and CT features | 301 (not applicable)",
     "location": "Table 1, Wang et al42 prognostic model row (predictors and development sample size)", "source_kind": "table"},
    {"exact_quote": "Wang et al42 | Low | Unclear | Unclear | High",
     "location": "Table 2, Diagnostic imaging row for Wang et al42", "source_kind": "table"},
    {"exact_quote": "Wang et al42 | Low | Low | Low | High",
     "location": "Table 2, Prognosis row for Wang et al42", "source_kind": "table"},
    {"exact_quote": "Table 2: Risk of bias assessment (using PROBAST) based on four domains across 51 studies that created prediction models for coronavirus disease 2019",
     "location": "Table 2 caption", "source_kind": "table"},
    {"exact_quote": "Twenty four of the 51 studies had a high risk of bias for the participants domain (table 2)",
     "location": "Risk of bias section (sec21)", "source_kind": "text"},
]
for a in anchors:
    assert norm(a['exact_quote']) in paper_n, a['exact_quote']

rationale = (
    "WITHDRAWN. The Meta-Reviewer's Table 1 evidence genuinely invalidates my Round 1 arithmetic-error framing, as I verified independently. "
    "Table 1 lists Wang et al42 for two different models: a diagnostic model in inpatients with suspected covid-19, with predictors listed as 'Not applicable', and a prognostic model in inpatients with confirmed covid-19 predicting length of hospital stay, with predictors 'Age and CT features'. "
    "Table 2 is grouped by model category, so its two Wang et al42 rows (Predictors/Outcome Unclear/Unclear under Diagnostic imaging and Low/Low under Prognosis) are category-specific ratings for those distinct models, not a contradictory duplicate rating of one study model. "
    "The caption's reference to 51 studies counts distinct studies: the table has 52 category rows because one study contributed models to two categories. "
    "My new hardcoded recount (VerificationCommand, zero local file reads) confirms the text's distinct-study totals: High counts are 24 for Participants, 6 for Predictors and 18 for Outcome under both row and distinct-study counting, and 50 distinct studies (all but one) are High for Analysis, because Wang et al42 is not High in either differing domain. "
    "There is therefore no numbering contradiction in the stated domain totals or in the overall high risk-of-bias conclusion, and I withdraw this ticket as an overstated presentation complaint rather than a table arithmetic error."
)

submission = {
    "challenged_responses": [
        {
            "ticket_id": "tkt_6f03c5c3951e",
            "decision": "WITHDRAWN",
            "rationale": rationale,
            "anchors": anchors,
            "verification_command": {
                "command": command,
                "working_subdir": "analysis",
                "expected_exit_code": 0,
                "observed_summary": stdout,
            },
        }
    ],
    "meta_ticket_decisions": [],
}

out = root / 'analysis/pkt_e441211f3e04_submission.json'
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print(f"wrote {out}")
