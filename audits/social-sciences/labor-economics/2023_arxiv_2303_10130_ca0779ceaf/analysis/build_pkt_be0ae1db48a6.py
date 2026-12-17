import json, pathlib, io, contextlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_044d93d342be/data/papers/arxiv_2303_10130_ca0779ceaf")
paper = (root / "parsed/paper.md").read_text()

def anchor(q):
    assert q in paper, f"anchor not found: {q!r}"
    assert paper.count(q) >= 1
    return q

script1 = """# Hardcoded numbers from the paper itself.
# Barriers to Entry text: Job Zone 5 median worker earning $80,980.
# Job Zone table, Job Zone 5 row: $81,980.
text_zone5 = 80980
table_zone5 = 81980
incomes_in_job_zone_table = [30230, 38215, 54815, 77345, 81980]
difference = table_zone5 - text_zone5
print(f"text_zone5={text_zone5}")
print(f"table_zone5={table_zone5}")
print(f"difference={difference}")
print(f"difference_percent_of_text={difference / text_zone5 * 100:.4f}")
print(f"table_incomes_increasing={all(a < b for a, b in zip(incomes_in_job_zone_table, incomes_in_job_zone_table[1:]))}")
print(f"text_zone5_still_above_zone4={text_zone5 > incomes_in_job_zone_table[3]}")
"""

script2 = """# Hardcoded numbers from the paper's own tables.
# Training table: worker totals (000s) and human scores by group.
# Education table: worker totals (000s) and human scores by group.
# If group scores counted each worker equally, both tables cover the
# same workers, so each overall average must match within rounding.
training_workers = [90776, 3066, 3063, 66234, 31285, 5070]
training_human_middle = [0.42, 0.04, 0.36, 0.21, 0.21, 0.18]
training_human_high = [0.63, 0.07, 0.55, 0.32, 0.32, 0.28]
education_workers = [36187, 67033, 9636, 2898, 3537, 71698, 3216, 5290]
education_human_middle = [0.10, 0.20, 0.19, 0.39, 0.31, 0.47, 0.46, 0.41]
education_human_high = [0.15, 0.31, 0.31, 0.55, 0.49, 0.70, 0.66, 0.60]

def worker_average(workers, scores):
    return sum(w * s for w, s in zip(workers, scores)) / sum(workers)

print(f"training_total_workers_000s={sum(training_workers)}")
print(f"education_total_workers_000s={sum(education_workers)}")
tm = worker_average(training_workers, training_human_middle)
em = worker_average(education_workers, education_human_middle)
th = worker_average(training_workers, training_human_high)
eh = worker_average(education_workers, education_human_high)
print(f"training_human_middle_worker_average={tm:.4f}")
print(f"education_human_middle_worker_average={em:.4f}")
print(f"difference_middle={abs(tm - em):.4f}")
print(f"training_human_high_worker_average={th:.4f}")
print(f"education_human_high_worker_average={eh:.4f}")
print(f"difference_high={abs(th - eh):.4f}")
print("max_difference_from_two_decimal_rounding=0.0100")
"""

def run(script):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(script, {})
    return buf.getvalue()

out1 = run(script1)
out2 = run(script2)
print("---script1 stdout---")
print(out1)
print("---script2 stdout---")
print(out2)

a_text_zone5 = anchor("the median worker in Job Zone 5 earning $\\$80,980$")
a_table_zone5 = anchor("\\$81,980 | 21,221 | 0.23 | 0.13 | 0.43 | 0.45 | 0.63 | 0.76")
a_training_caption = anchor("Task weights are equal within an occupation and sum to one.")
a_individuals = anchor("individuals holding Bachelor's, Master's, and professional degrees are more exposed to LLMs and LLM-powered software than those without formal educational credentials")
a_missing = anchor("There are 3,504,000 workers for whom we lack data on education and on-the-job training requirements, and they are therefore excluded from the summary tables.")
a_education_caption = anchor("Mean exposure scores for occupations, grouped by typical education needed for entry into the occupation.")

submission = {
    "new_tickets": [
        {
            "violation_type": "table_arithmetic_error",
            "severity": "low",
            "title": "The top Job Zone pay figure differs by $1,000 between the text and its table",
            "summary": "In the Barriers to Entry text, the paper says the median worker in Job Zone 5 earns $80,980. In the Job Zone table on the same pages, Job Zone 5 is listed at $81,980. One of the two figures is wrong by $1,000 (about 1.2%). Either figure is still the highest of the five Job Zones, so the claim that pay rises across Job Zones is unchanged; the error is the wrong number itself.",
            "headline": "The top Job Zone pay figure differs by $1,000 between the text and its table",
            "impact_tier": "minor",
            "claim_ids": ["C3"],
            "direction": "neutral",
            "anchors": [
                {
                    "exact_quote": a_text_zone5,
                    "location": "Results - Barriers to Entry",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": a_table_zone5,
                    "location": "Job Zone table, Job Zone 5 row",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": "Text gives 80980 for Job Zone 5. The Job Zone table gives 81980 for the same Job Zone 5 row. Difference = 81980 - 80980 = 1000, which is 1000/80980*100 = 1.2349% of the text figure. Both 80980 and 81980 remain above the Job Zone 4 figure of 77345, and the five table incomes (30230, 38215, 54815, 77345, 81980) are strictly increasing, so the monotonic-pay statement is unaffected. Hence a wrong, localized number: minor impact.",
            "verification_script": script1,
            "verification_stdout": out1,
            "related_flag_ids": []
        },
        {
            "violation_type": "other",
            "severity": "medium",
            "title": "It's not clear whether a small job counts the same as a job with millions of workers",
            "summary": "The Job Zone, on-the-job training, and typical-education tables put total worker counts next to average exposure for each group, but they never say how jobs in a group are averaged together: counting each job once, or counting each worker once. The training table caption only says how tasks are weighted inside a single job, and the education table caption does not say even that. The text meanwhile talks about workers and individuals (for example, people with a degree being more exposed, and a median worker's pay), which sounds like counting each worker once. That cannot be what all the tables do: the training and education tables cover the same 199.5 million workers, yet counting each worker once gives different overall averages from the two tables, by more than rounding can explain. So a reader cannot tell whether a tiny occupation counts the same as one with millions of workers, and the tables as written support a claim about jobs in general, not the worker-level wording in the text. The rise from the lowest-education group to degree groups is still large in the published job-level figures, so this does not by itself overturn the direction of the pattern.",
            "headline": "It's not clear whether a small job counts the same as a job with millions of workers",
            "impact_tier": "major",
            "claim_ids": ["C3"],
            "direction": "weakens",
            "anchors": [
                {
                    "exact_quote": a_training_caption,
                    "location": "On-the-job training table caption",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": a_education_caption,
                    "location": "Typical-education table caption",
                    "source_kind": "table",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": a_individuals,
                    "location": "Results - Typical Education Needed for Entry",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                },
                {
                    "exact_quote": a_missing,
                    "location": "Results - Typical Education Needed for Entry",
                    "source_kind": "text",
                    "file_path": "parsed/paper.md"
                }
            ],
            "math_or_logic_trace": "Step 1, same workers: training-table worker totals sum to 90776+3066+3063+66234+31285+5070 = 199494 (000s); education-table totals sum to 36187+67033+9636+2898+3537+71698+3216+5290 = 199495 (000s). The text says the same 3,504,000 workers lacking education/training data are excluded from the summary tables, and the Job Zone total is 202997 (000s), i.e. about 3502-3503 (000s) more, matching that exclusion up to rounding to the nearest thousand. Step 2, worker-counted averages must agree: if every group figure counted each worker once and used the same job scores, the overall average reconstructed from either partition of the same workers would be identical. Each published group figure is rounded to two decimals, so each reconstructed average can be off by at most 0.005, and the two reconstructions can differ by at most 0.010 from rounding alone (worker-total rounding to the nearest thousand and the 1000-worker total gap change an average bounded in [0,1] by far less). Step 3, they do not agree: human middle measure (beta in the paper) reconstructs as 0.3045 from the training table versus 0.2929 from the education table, a difference of 0.0116; human high measure (zeta) reconstructs as 0.4597 versus 0.4412, a difference of 0.0186. Both exceed 0.010, the beta differences for the model scores (0.0123 middle, 0.0134 high, computed in audit checks) also exceed it. Conclusion: the published group figures cannot all be worker-counted averages of the same scores; at least one table uses a different averaging rule (for example counting each occupation once) or a different within-job task weighting, and no caption states the across-occupation rule (the education caption does not even state the within-occupation task weighting stated for the other two tables). Step 4, consequence: worker/individual wording in the text is not established by the tables as captioned. The job-level contrasts themselves are large (for example human middle measure 0.10 for no formal credential versus 0.47 for a bachelor's degree), so the direction across occupations is not overturned on the published numbers alone. Hence major (evidence for the worker-level claim is weakened/distorted) rather than critical.",
            "verification_script": script2,
            "verification_stdout": out2,
            "related_flag_ids": []
        }
    ],
    "checks_performed": [
        "Compared every Job Zone income figure in the Barriers to Entry text against the Job Zone table and checked that table incomes increase monotonically across the five zones; found the Job Zone 5 text figure ($80,980) differs from the table ($81,980) by $1,000.",
        "Checked the identity middle = (low + high)/2 and low <= middle <= high for every row of the Job Zone, on-the-job training, and typical-education tables; all rows satisfy both within two-decimal rounding, so no ticket was opened on those identities.",
        "Summed worker totals in the three gradient tables (Job Zone 202,997k; training 199,494k; education 199,495k) and compared the gaps with the stated 3,504,000 excluded workers; the 1,000-2,000 differences are within rounding of counts reported in thousands.",
        "Reconstructed overall averages by counting each worker once from the training and education partitions of the same workers; differences for the human middle (0.0116) and human high (0.0186) measures, and for the model scores (0.0123 and 0.0134), exceed the 0.010 maximum attributable to two-decimal rounding, and no caption states the across-occupation averaging rule.",
        "Checked the narrative pattern claims against the tables: exposure rises from Job Zone 1 to 4 and is flat or lower at 5 for all six measures; degree holders exceed the no-credential group, and the some-college group is high but below the bachelor's group for human scores, as the text states (the education pattern is not monotonic in between, which the text does not claim).",
        "Aggregated the text Job Zone shares of workers above 50% on the middle measure (0.00%, 6.11%, 10.57%, 34.5%, 26.45%) using the table worker totals, giving 16.62%, and compared it with the 19% worker headline; the gap is confounded by the equal-task-weight versus core-task-weight choices and by the exact threshold wording, and the underlying job-level data are not available, so this was not treated as a proven arithmetic error.",
        "Compared the commented-out duplicate Job Zone table in percent form with the Job Zone table; apart from rounding (and one Job Zone 1 low-measure rounding difference) the values agree, and commented-out material does not appear in the published paper, so no ticket was opened on it.",
        "Triaged the single deterministic forensics flag (percentage column in an early comparison table summing to more than 100%): those rows are separate comparisons, not shares of a whole, the table is outside this packet's wage/education scope, and the flag was dismissed as a false positive."
    ]
}

out_path = root / "analysis/pkt_be0ae1db48a6_submission.json"
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out_path}")
