import json, pathlib, subprocess, sys

root = pathlib.Path('/tmp/apr-swarm-work/paper_c6dfdbf976c8/data/papers/10_1186_s40537_023_00727_2_eeebebd10e')
paper_path = root / 'parsed/paper.md'
lines = paper_path.read_text(encoding='utf-8').splitlines()

def line(n):
    # 1-based line in paper.md
    return lines[n-1].strip()

def frag(n, start=None, end_marker=None):
    s = lines[n-1]
    if start is not None:
        i = s.index(start)
        s = s[i:]
    if end_marker is not None:
        j = s.index(end_marker) + len(end_marker)
        s = s[:j]
    return s.strip()

# Anchor fragments, extracted directly from paper lines to guarantee exactness
a_630 = frag(203, start="We have reviewed more than 630")
a_227 = line(204)  # papers on the topics ... 2022-
a_rest = line(205)  # 2023, 205 papers ... and 45
a_2019 = frag(206, end_marker="papers were published in 2019.")
a_window_start = line(201)  # We have reviewed ... during 2019-
a_window_end = line(202)  # 2022, mainly from...
a_dup1 = line(222)
a_dup2 = line(223)
a_bool = line(217)

for a in [a_630, a_227, a_rest, a_2019, a_window_start, a_window_end, a_dup1, a_dup2, a_bool]:
    assert a in paper_path.read_text(encoding='utf-8'), a

script1 = '''# Numbers hard-coded from the Survey methodology paragraph:
# 227 papers in 2022-2023, 205 in 2021, 39 in 2020, 45 in 2019; total claimed as more than 630.
counts = {
    "2022-2023": 227,
    "2021": 205,
    "2020": 39,
    "2019": 45,
}
total_from_breakdown = sum(counts.values())
smallest_total_more_than_630 = 631
gap = smallest_total_more_than_630 - total_from_breakdown
print(f"Yearly counts: {counts}")
print(f"Sum of yearly counts = {total_from_breakdown}")
print(f"Smallest integer consistent with 'more than 630' = {smallest_total_more_than_630}")
print(f"Minimum unexplained gap = {gap}")
print(f"Breakdown sum reaches the claimed total: {total_from_breakdown >= smallest_total_more_than_630}")
assert total_from_breakdown == 516
assert gap == 115
'''

script2 = '''# Hard-coded from the Survey methodology paragraph:
# stated window is 2019-2022, but the breakdown uses a combined 2022-2023 bucket.
stated_start = 2019
stated_end = 2022
breakdown_labels = ["2022-2023", "2021", "2020", "2019"]
years_in_breakdown = []
for label in breakdown_labels:
    if "-" in label:
        start, end = label.split("-")
        years_in_breakdown.extend(range(int(start), int(end) + 1))
    else:
        years_in_breakdown.append(int(label))
outside_window = [y for y in years_in_breakdown if y < stated_start or y > stated_end]
combined_2022_2023_count = 227
print(f"Stated window: {stated_start}-{stated_end}")
print(f"Years appearing in the breakdown: {sorted(set(years_in_breakdown))}")
print(f"Years in breakdown but outside stated window: {outside_window}")
print(f"Papers in combined 2022-2023 bucket (2022 and 2023 not split): {combined_2022_2023_count}")
assert outside_window == [2023]
'''

script3 = '''# The 33 search entries listed in Survey methodology, transcribed with straight quotes.
# Counting identical entries shows one exact duplicate.
from collections import Counter

queries = [
    "Deep Learning",
    "Data scarcity",
    "Convolutional Neural Network",
    "Deep Learning AND Architectures",
    "(Deep Learning) AND (learning techniques)",
    "Deep Learning AND detection OR classification OR segmentation OR Localization",
    "Deep Learning AND lack of training data",
    "Deep Learning AND Transfer Learning",
    "Deep Learning AND Generative Adversarial Networks",
    "Generative Adversarial Networks",
    "Generative Adversarial Networks types",
    "Generative Adversarial Networks applications",
    "Deep Learning AND small dataset",
    "Deep Learning AND Electromagnetic Imaging",
    "Deep Learning AND Civil Structural Health Monitoring",
    "Deep Learning AND Meteorology",
    "Deep Learning AND Civil Structural Health Monitoring",
    "Deep Learning AND Wireless Communications",
    "Deep Learning AND Fluid Mechanics",
    "Physics-Informed Neural Network",
    "Deep Learning AND vulnerabilities",
    "Industrial Automation AND Transfer Learning",
    "Medical Imaging AND Transfer Learning",
    "Deep Learning AND Cybersecurity",
    "Wireless Communication AND Transfer Learning",
    "Plant Diseases AND Transfer Learning",
    "Natural Language Processing AND Transfer Learning",
    "Machinery Fault AND Transfer Learning",
    "Software Defect AND Transfer Learning",
    "Activity Recognition AND Transfer Learning",
    "Object Detection AND Transfer Learning",
    "Internet of Things AND Transfer Learning",
    "Trustworthy data AND Deep Learning",
]
counts = Counter(queries)
duplicates = {q: c for q, c in counts.items() if c > 1}
print(f"Listed entries = {len(queries)}")
print(f"Distinct entries = {len(counts)}")
print(f"Duplicate entries = {duplicates}")
assert len(queries) == 33
assert len(counts) == 32
assert duplicates == {"Deep Learning AND Civil Structural Health Monitoring": 2}
'''

script4 = '''# One listed search is written as:
# ("Deep Learning" AND "detection" OR "classification" OR "segmentation" OR "Localization")
# With the usual precedence (AND before OR), this means
# (Deep Learning AND detection) OR classification OR segmentation OR Localization,
# not Deep Learning AND (detection OR classification OR segmentation OR Localization).

def as_written(deep_learning, detection, classification, segmentation, localization):
    return (deep_learning and detection) or classification or segmentation or localization

def grouped_with_deep_learning(deep_learning, detection, classification, segmentation, localization):
    return deep_learning and (detection or classification or segmentation or localization)

# Example: no Deep Learning term, but the word classification is present.
case = (False, False, True, False, False)
print(f"Example case (Deep Learning, detection, classification, segmentation, Localization) = {case}")
print(f"As written, search matches: {as_written(*case)}")
print(f"If Deep Learning was meant to apply to all terms, search matches: {grouped_with_deep_learning(*case)}")

differ = 0
total = 0
for dl in (False, True):
    for det in (False, True):
        for cls in (False, True):
            for seg in (False, True):
                for loc in (False, True):
                    total += 1
                    if as_written(dl, det, cls, seg, loc) != grouped_with_deep_learning(dl, det, cls, seg, loc):
                        differ += 1
print(f"Assignments where the two readings differ = {differ} of {total}")
assert as_written(*case) is True
assert grouped_with_deep_learning(*case) is False
assert differ == 14 and total == 32
'''

def run_script(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"script failed:\n{r.stdout}\n{r.stderr}")
    return r.stdout.rstrip("\n")

out1, out2, out3, out4 = run_script(script1), run_script(script2), run_script(script3), run_script(script4)
print(out1); print(out2); print(out3); print(out4)

def anchor(q, loc="Survey methodology"):
    return {"exact_quote": q, "location": loc, "source_kind": "text"}

tickets = [
    {
        "violation_type": "table_arithmetic_error",
        "severity": "high",
        "title": "Yearly counts do not add up to the stated total",
        "headline": "The yearly counts add to 516 papers, not more than 630",
        "impact_tier": "major",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "In the Survey methodology section the paper says it reviewed more than 630 papers, then gives yearly counts of 227 papers for 2022-2023, 205 for 2021, 39 for 2020 and 45 for 2019. Those four counts sum to 516, at least 115 fewer than the smallest total that is more than 630. Either the stated total, one or more yearly counts, or a whole group of papers from other years is missing or wrong, so the claimed size and coverage of the review cannot be trusted as written.",
        "anchors": [anchor(a_630), anchor(a_227), anchor(a_rest), anchor(a_2019)],
        "math_or_logic_trace": "227 + 205 + 39 + 45 = 516. 'More than 630' means at least 631 papers. 631 - 516 = 115, so at least 115 papers are unexplained by the yearly breakdown that is presented as the breakdown of the reviewed papers. If the missing papers were from years outside 2019-2023, that would also contradict the stated 2019-2022 window in the same paragraph.",
        "verification_script": script1,
        "verification_stdout": out1,
    },
    {
        "violation_type": "sample_size_drift",
        "severity": "medium",
        "title": "Stated publication window excludes 2023 but the counts include 2023",
        "headline": "The paper says 2019-2022, then counts papers from 2023",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "The same paragraph first says the reviewed papers were published during 2019-2022, mainly from 2021 and 2022. The next sentences then count 227 papers published in 2022-2023. The year 2023 is outside the stated window, and putting 2022 and 2023 in one combined bucket makes it impossible to tell how many papers fall outside the window or to check the claim that the review mainly covers 2021 and 2022. The window or the bucket needs correction and splitting.",
        "anchors": [anchor(a_window_start), anchor(a_window_end), anchor(a_227), anchor(a_rest)],
        "math_or_logic_trace": "Stated window = {2019, 2020, 2021, 2022}. Breakdown years = {2019, 2020, 2021, 2022, 2023} because the first bucket is labelled 2022-2023. 2023 is in the breakdown but not in the stated window. The combined bucket of 227 papers does not state how many are from 2022 and how many from 2023, so neither the outside-window share nor the mainly-2021-and-2022 claim can be verified from the text.",
        "verification_script": script2,
        "verification_stdout": out2,
    },
    {
        "violation_type": "other",
        "severity": "low",
        "title": "Same search phrase is listed twice",
        "headline": "One search phrase appears twice in the list of searches",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "neutral",
        "summary": "The list of searches in the Survey methodology section includes the Civil Structural Health Monitoring search with Deep Learning twice, once before the Meteorology search and again right after it. Counting the entries as listed gives 33 entries but only 32 different searches. Repeating a search would not change the results if it were run again, so this is a small error, but it shows the reported search list was not cleaned up before publication.",
        "anchors": [anchor(a_dup1), anchor(a_dup2)],
        "math_or_logic_trace": "Transcribing the 33 listed entries and counting identical entries gives: listed = 33, distinct = 32, and the only duplicate is the Deep Learning and Civil Structural Health Monitoring query, which occurs 2 times. The two quoted fragments show the same phrase appearing on consecutive lines of the search list, separated only by the Meteorology search.",
        "verification_script": script3,
        "verification_stdout": out3,
    },
    {
        "violation_type": "other",
        "severity": "medium",
        "title": "One search phrase joins its terms in a way that changes its meaning",
        "headline": "One search as written would fetch papers with no Deep Learning term",
        "impact_tier": "minor",
        "claim_ids": ["C2"],
        "direction": "weakens",
        "summary": "One listed search combines Deep Learning with detection, classification, segmentation and Localization without grouping the last four words together. Under the usual search rules, where AND is applied before OR, the search as written means Deep Learning with detection, OR classification alone, OR segmentation alone, OR Localization alone. That would fetch any paper mentioning classification even if it never mentions Deep Learning. Every other Deep Learning search in the list keeps Deep Learning paired with a single topic, so this one search cannot be re-run exactly as written to reproduce the intended set.",
        "anchors": [anchor(a_bool)],
        "math_or_logic_trace": "As written: (Deep Learning AND detection) OR classification OR segmentation OR Localization. Grouped reading apparently intended by the surrounding list: Deep Learning AND (detection OR classification OR segmentation OR Localization). Example Deep Learning=False, classification=True, all others False: as written = True, grouped = False. Enumerating all 32 truth assignments, the two readings differ in 14 cases, all with Deep Learning absent and at least one of classification, segmentation or Localization present.",
        "verification_script": script4,
        "verification_stdout": out4,
    },
]

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Added the four yearly counts in Survey methodology (227 + 205 + 39 + 45 = 516) and compared the sum with the stated total of more than 630 papers.",
        "Compared the stated publication window 2019-2022 with the years in the yearly breakdown, which includes a combined 2022-2023 bucket.",
        "Counted the six named publishers (IEEE, Elsevier, Nature, ACM, Wiley and Springer): the count of six matches the names given, plus arXiv mentioned separately, so no ticket was opened for publisher coverage.",
        "Counted the five paper groups listed in Survey methodology (learning techniques; architectures; tips and trustworthy requirements; solutions; applications): five groups are listed as claimed, so no ticket was opened for the group count.",
        "Transcribed and counted all 33 listed search entries, finding 32 distinct entries and one exact duplicate.",
        "Checked the one search entry that mixes AND with several OR terms by evaluating both possible groupings over all truth assignments.",
        "Checked the deterministic forensics summary, which reported no flags, and verified each proposed flaw directly from the Survey methodology text with standalone calculations.",
    ],
}

out_path = root / 'analysis/pkt_899b6fef9956_submission.json'
out_path.write_text(json.dumps(submission, ensure_ascii=False, indent=2) + "\n", encoding='utf-8')
print(f"Wrote {out_path}")
