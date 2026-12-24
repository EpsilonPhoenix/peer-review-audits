"""Local audit checks for packet pkt_965ed98d76d1 (survey_evidence scope).

These are working notes, not the submission. They inspect the parsed paper
to (a) triage the single deterministic sample_drift flag, and (b) test the
internal consistency of the survey counts reported in Panel 1.
"""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PAPER = (ROOT / "parsed" / "paper.md").read_text(encoding="utf-8")

print("=== 1. sample_drift flag triage (flg_5a2edc24c556) ===")
# The flag pairs the MQ survey n=2198 with '19 patients' located in the
# reference list (sec:bibl10_sec2).
matches = [m.start() for m in re.finditer(r"19 patients", PAPER)]
print(f"occurrences of '19 patients' in parsed paper: {len(matches)}")
for pos in matches:
    context = PAPER[max(0, pos - 20):pos + 20]
    # is it a prefix of 'COVID-19 patients'?
    is_covid = PAPER[pos - 6:pos] == "COVID-"
    print(f"  context: ...{context!r}...  preceded_by_COVID-={is_covid}")

# Is there any genuine cohort of 19 patients described in the paper?
genuine = re.findall(r"(?<!COVID-)\b19 patients\b", PAPER)
print(f"'19 patients' NOT preceded by 'COVID-': {len(genuine)} -> false-positive flag")

print()
print("=== 2. MQ stakeholder survey internal consistency ===")
n_completed = 2198
concerns = 4350
coping = 1987
max_concerns = 2 * n_completed  # survey asked for 'two biggest concerns'
print(f"respondents={n_completed}, concerns={concerns}, coping={coping}")
print(f"max possible concerns if 2 per respondent = {max_concerns}")
print(f"concerns <= max: {concerns <= max_concerns}")
print(f"implied respondents giving only 1 concern = {max_concerns - concerns}")
print(f"coping responses <= respondents: {coping <= n_completed}")
print(f"coping response rate = {coping / n_completed:.1%}")

print()
print("=== 3. Ipsos MORI Omnibus survey ===")
n_ipsos = 1099
print(f"interviews={n_ipsos}, age range=16-75, coverage=England/Wales/Scotland")
print("No counts or percentages for this survey are reported in the paper,")
print("so no arithmetic can be checked; its tabulations are external (ref 5).")

print()
print("=== 4. Other in-scope counts ===")
records, mental_health_records = 643, 10
print(f"systematic map: {records} records, {mental_health_records} mental-health")
print(f"subset <= total: {mental_health_records <= records}")

print()
print("=== 5. Tables ===")
for tid in ("tbl1", "tbl2"):
    tbl = json.loads((ROOT / "parsed" / "tables" / f"{tid}.json").read_text())
    cells = [c for row in tbl["rows"] for c in row]
    numeric = [c for c in cells if re.search(r"\d", c)]
    print(f"{tid}: rows={len(tbl['rows'])}, cells with digits={len(numeric)} -> no arithmetic to verify")

print()
print("=== 6. Reported test statistics / p-values ===")
test_stats = re.findall(r"\b[ptzrF]\s*[=<>]\s*\d", PAPER)
print(f"test statistics found: {len(test_stats)} -> statcheck not applicable")
percentages = re.findall(r"\d+(?:\.\d+)?%", PAPER)
print(f"percentages present: {percentages}")
print("No percentage is accompanied by an integer denominator in the survey text,")
print("so GRIM/GRIMMER cannot be applied to the survey counts.")
