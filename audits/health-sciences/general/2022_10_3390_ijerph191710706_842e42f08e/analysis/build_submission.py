import json, pathlib, subprocess, sys

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_9f97d3dfa677/data/papers/10_3390_ijerph191710706_842e42f08e")
lines = (ROOT / "parsed/paper.md").read_text().splitlines()
full_text = "\n".join(lines)

def anchor(marker, location, kind="text"):
    assert marker in full_text, f"marker not found: {marker!r}"
    return {"exact_quote": marker, "location": location, "source_kind": kind}

def run_script(name, script):
    p = ROOT / "analysis" / name
    p.write_text(script)
    r = subprocess.run([sys.executable, str(p)], capture_output=True, text=True)
    print(f"--- {name} exit={r.returncode}")
    print(r.stdout)
    if r.stderr:
        print("STDERR:", r.stderr)
    assert r.returncode == 0
    return r.stdout.strip()

# ---------------- scripts ----------------
s_stress_hq = """# Section 3.7 high-quality stress studies [43,44,57] and their Table A1 / Section 3.3 values:
# Gosnell et al. [57]: 8.3% severe or extremely severe stress
# Hammen et al. [43]: 76% moderate or greater stress
# Fimian et al. [44]: 87.1% moderately-to-very stressful
# Section 3.7 reports the median of these three studies as 67.0%.
values = [8.3, 76.0, 87.1]
sorted_values = sorted(values)
median_value = sorted_values[len(values) // 2]
print("sorted values for studies [43,44,57]:", sorted_values)
print(f"median of the three cited studies: {median_value:.1f}%")
print("median reported in Section 3.7: 67.0%")
print(f"difference: {median_value - 67.0:.1f} percentage points")
print(f"reported median matches computed median: {median_value == 67.0}")
print("The 67% figure in Section 3.3 belongs to Proctor et al. [45], which is not one of [43,44,57].")
"""

s_burnout_hq = """# Section 3.7: high-quality burnout from three studies [25,46,47], range 25.12% to 74%, median 60.9%.
# Table A1 values for the three cited studies:
mendez_25 = {"high": 33.3, "low": 39.1, "moderate": 27.6}
martinez_46_profiles = [48.37, 25.12, 26.51]
okwaraji_47 = {"EE": 40.0, "DP": 39.4, "reduced_PA": 36.8}
# Pohl et al. [48] Table A1 severity partition (study 48 is not in the cited trio):
pohl_48 = {"mild": 26.0, "moderate": 70.9, "severe": 3.1}
print(f"Mendez [25] moderate + high = {mendez_25['moderate'] + mendez_25['high']:.1f} (reported median: 60.9)")
print(f"Martinez [46] profile shares sum = {round(sum(martinez_46_profiles), 2)}")
print(f"Pohl [48] moderate + severe = {pohl_48['moderate'] + pohl_48['severe']:.1f} (reported upper bound: 74%)")
cited_single_values = list(mendez_25.values()) + martinez_46_profiles + list(okwaraji_47.values())
print("74.0 appears as a single Table A1 value for [25,46,47]:", 74.0 in cited_single_values)
print("60.9 appears as a single Table A1 value for [25,46,47]:", 60.9 in cited_single_values)
print("study 48 (Pohl) is in cited trio [25,46,47]:", 48 in [25, 46, 47])
"""

s_depression_hq = """# Section 3.7 names five high-quality depression studies [44,47,57,63,64],
# then gives the lowest value as 4% [45] and the highest as 77% [65].
listed_five = {44, 47, 57, 63, 64}
extreme_refs = {45, 65}
print("listed five studies:", sorted(listed_five))
print("references given for the two extremes:", sorted(extreme_refs))
print("extreme references outside the listed five:", sorted(extreme_refs - listed_five))
# Table A2, Jones-Rincon et al. [65]: major depression 65.8% in the anxiety group, 11.2% in the no-anxiety group.
anxiety_group = 65.8
no_anxiety_group = 11.2
print(f"65.8 + 11.2 = {anxiety_group + no_anxiety_group:.1f} (reported highest value: 77%)")
print(f"largest subgroup rate: {max(anxiety_group, no_anxiety_group):.1f}%")
print(f"77% exceeds the largest subgroup rate (any overall weighted average must lie between 11.2% and 65.8%): {77.0 > max(anxiety_group, no_anxiety_group)}")
# Proctor et al. [45] Table A2 row does report 4% clinical depression (10 of 256):
print(f"Proctor [45] clinical depression 10/256 = {round(100 * 10 / 256):.0f}% (the reported 4% low extreme), but study 45 is not in the listed five")
"""

s_median_partition = """# Sections 3.3-3.6 each report an overall median and two period medians
# (2020-2022 and up until 2019), which together partition the same studies by period.
# If the periods partition one set of values, the combined median must lie
# between the two period medians: at least half of each period's values lie at
# or below that period's median, so at least half of all values lie at or below
# the larger period median.
data = {
    "stress": (32.5, 10.7, 33.9),
    "burnout": (28.8, 27.6, 25.09),
    "anxiety": (26.0, 38.9, 26.0),
    "depression": (30.7, 23.5, 24.1),
}
for outcome, (overall, post_2020, pre_2020) in data.items():
    lo = min(post_2020, pre_2020)
    hi = max(post_2020, pre_2020)
    inside = lo <= overall <= hi
    print(f"{outcome}: overall median {overall}%, period medians {post_2020}% and {pre_2020}% -> allowed range [{lo}, {hi}], inside: {inside}")
# Empirical sanity check of the bound with a fixed seed:
import random
import statistics
random.seed(20220827)
violations = 0
for _ in range(20000):
    a = [random.uniform(0, 100) for _ in range(random.randint(1, 12))]
    b = [random.uniform(0, 100) for _ in range(random.randint(1, 12))]
    combined = statistics.median(a + b)
    lo = min(statistics.median(a), statistics.median(b))
    hi = max(statistics.median(a), statistics.median(b))
    if combined < lo - 1e-9 or combined > hi + 1e-9:
        violations += 1
print("randomised combined-median bound violations in 20000 trials:", violations)
"""

s_stress_all = """# Section 3.3 ranges. Hardcoded values are the paper's own Section 3.3 / Table A1 numbers.
# Othman et al. [42]: 25.3% mild-to-moderate plus 7.0% severe-to-extremely-severe equals the 32.3% overall stress rate.
print(f"Othman [42]: 25.3 + 7.0 = {25.3 + 7.0:.1f} (overall stress rate given in Section 3.3: 32.3%)")
print("=> the 7.0% used as the pre-2020 minimum is the severe subset of that 32.3% overall rate, not a separate study's overall prevalence")
# Ratanasiripong et al. [40]: Section 3.3 describes the 6.0% minimum itself as severe-to-highly-severe stress.
# Genoud et al. [41]: the 66.0% used as the 2020-2022 maximum is a Table A1 'below average' share.
print("Ratanasiripong [40] 6.0% minimum: described in Section 3.3 as severe-to-highly-severe stress only")
print("Genoud [41] 66.0% maximum: Table A1 value is 66% below average for stress, depression and anxiety")
print("Desouky [28] 100% maximum: Table A1 occupational-stress rate at any level")
print("=> the range compares severe-only subsets and a below-average share against any-level overall rates")
"""

s_burnout_all = """# Section 3.4 ranges. Hardcoded values are the paper's own Table A1 numbers.
# Shukla et al. [7] depersonalisation partition: high 20.0 + average 16.56 + low 63.43.
dp_total = 20.0 + 16.56 + 63.43
print(f"Shukla [7] depersonalisation high+average+low = {dp_total:.2f} (a partition of 100%)")
print("=> 63.43% is the LOW depersonalisation category, yet Section 3.4 calls it the highest pre-2020 burnout prevalence")
print("Shukla [7] 2.81% used as the overall minimum: Table A1 wording is average burnout on all 3 sub-scales (high on all 3 = 11.88%)")
# Pohl et al. [48] severity partition: mild 26.0 + moderate 70.9 + severe 3.1.
pohl_total = 26.0 + 70.9 + 3.1
print(f"Pohl [48] mild+moderate+severe = {pohl_total:.1f} (a partition of 100%)")
print("=> Section 3.4 post-2020 minimum 3.1% (severe share) and maximum 70.9% (moderate share) are two shares of this single study, not the range across studies")
"""

s_anxiety_all = """# Section 3.5 ranges. Hardcoded values are the paper's own Section 3.5 / Table A1 / Table A2 numbers.
# Desouky et al. [28] anxiety categories: little 17.6 + mild 23.2 + severe 7.0 + very severe 19.7.
cat_sum = 17.6 + 23.2 + 7.0 + 19.7
print(f"Desouky [28] anxiety categories sum = {cat_sum:.1f} (overall anxiety rate in Table A2: 67.5%)")
print("=> the 7.0% used as the pre-2020 minimum is the severe-only category within a 67.5% overall rate")
# Overall minimum must equal the smaller period minimum if periods partition the same studies:
overall_min, post_min, pre_min = 4.9, 10.5, 7.0
print(f"overall minimum {overall_min}% vs period minima {post_min}% (2020-2022) and {pre_min}% (to 2019)")
print(f"overall minimum is below both period minima: {overall_min < min(post_min, pre_min)}")
print("Section 3.5 wording for 4.9%: teachers who reported an increase in anxiety from baseline (a change share, not prevalence)")
print("Genoud [41] 66.0% post-2020 maximum: Table A1 value is 66% below average for stress, depression and anxiety")
print("Gosnell [57] 10.5% post-2020 minimum: Table A2 value is non-refugees at severe/extremely-severe level (refugees: 41.2% at the same level)")
"""

s_depression_all = """# Section 3.6 ranges. Hardcoded values are the paper's own Section 3.6 / Table A2 numbers.
# Pohl et al. [48] depression partition: none 37.1 + mild 58.9 + moderate 3.5 + severe 0.6.
pohl_total = 37.1 + 58.9 + 3.5 + 0.6
any_dep = 58.9 + 3.5 + 0.6
print(f"Pohl [48] none+mild+moderate+severe = {round(pohl_total, 1)} (a partition of 100%)")
print(f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1}%" if False else f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1)}%")
print("=> 0.6% used as the overall and post-2020 minimum is the severe-only category, while about 63% of that sample had some depression")
# Desouky et al. [28]: mild 19.7 + moderate 2.8 + severe 0.7 equals the 23.2% overall depression rate.
print(f"Desouky [28]: 19.7 + 2.8 + 0.7 = {19.7 + 2.8 + 0.7:.1f} (overall depression rate in Table A2: 23.2%)")
print("=> 0.7% used as the pre-2020 minimum is the severe-only category")
print("Bianchi et al. [60] 85% pre-2020 maximum: figure is within teachers identified as burned out, not the whole sample")
print("Capone et al. [59] 85.7% post-2020 maximum: severe rating within the 'languishing' subgroup only (a 'flourishing' group is also reported)")
"""

# fix accidental syntax guard above by rebuilding that one print cleanly
s_depression_all = s_depression_all.replace(
    '''print(f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1}%" if False else f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1)}%")''',
    '''print(f"Pohl [48] any depression (mild+moderate+severe) = {round(any_dep, 1)}%")'''
)

tickets = []

tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "high",
    "title": "Wrong median for high-quality stress prevalence",
    "headline": "The high-quality stress median is 76%, not the reported 67%",
    "summary": "Section 3.7 lists three high-quality stress studies, with values of 8.3%, 76% and 87.1%, so the middle value is 76%. The reported median of 67.0% instead matches Proctor et al., a different study that is not among the three, leaving the high-quality stress median nine percentage points too low.",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        anchor("with a prevalence ranging from 8.3% to 87.1% [43,44,57]", "Section 3.7, high-quality stress studies [43,44,57]"),
        anchor("76% [43] and 87.1% [44] of teachers described their stress levels at their school as moderate", "Section 3.3, stress prevalences for studies [43] and [44]"),
        anchor("Refugee teachers 8.3% in the severe or extremely", "Table A1, Gosnell et al. [57] row"),
        anchor("studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%", "Section 3.7, reported medians"),
    ],
    "math_or_logic_trace": "The three cited studies contribute 8.3% [57], 76% [43] and 87.1% [44]. Sorted: 8.3, 76.0, 87.1; the middle value (median of three) is 76.0%, not the reported 67.0%. The 67% figure given elsewhere in Section 3.3 belongs to Proctor et al. [45], which is not one of the three cited studies.",
    "verification_script": s_stress_hq,
    "verification_stdout": run_script("_verify_stress_hq.py", s_stress_hq),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "High-quality burnout ceiling and median do not come from the cited studies",
    "headline": "The high-quality burnout ceiling does not come from the studies cited for it",
    "summary": "Section 3.7 gives a burnout range of 25.12% to 74% with a 60.9% median for studies [25,46,47]. Their Table A1 rows report quite different values (Mendez: 27.6% moderate and 33.3% high; Martinez: profile shares of 48.37%, 25.12% and 26.51%; Okwaraji: 40%, 39.4% and 36.8% across burnout dimensions), and none reports 74% or 60.9%. Those two numbers instead equal Mendez's moderate-plus-high sum and Pohl et al.'s moderate-plus-severe sum (70.9% + 3.1%), and Pohl et al. is not one of the three cited studies.",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        anchor("from 25.12% to 74% [25,46,47]", "Section 3.7, high-quality burnout range and cited studies"),
        anchor("studies were, respectively, 67.0%, 60.9%, 39.6%, and 14.%", "Section 3.7, reported medians"),
        anchor("33.3% high burnout", "Table A1, Mendez et al. [25] row"),
        anchor("48.37% low levels of EE, 25.12% high levels of", "Table A1, Martinez et al. [46] row"),
        anchor("40% emotional exhaustion EE", "Table A1, Okwaraji et al. [47] row"),
        anchor("26.0% mild, 70.9% moderate,", "Table A1, Pohl et al. [48] row"),
        anchor("and 3.1% severe burnout.", "Table A1, Pohl et al. [48] row"),
    ],
    "math_or_logic_trace": "Table A1 gives Mendez [25] as 33.3% high / 39.1% low / 27.6% moderate, Martinez [46] profile shares 48.37% / 25.12% / 26.51%, and Okwaraji [47] dimension rates 40% / 39.4% / 36.8% — none is 74% or 60.9% as a single reported value. The reported median 60.9% equals Mendez moderate+high (27.6+33.3), and the reported ceiling 74% equals Pohl [48] moderate+severe (70.9+3.1); study [48] is not in the cited trio [25,46,47], so the ceiling cannot be traced to the studies named for it.",
    "verification_script": s_burnout_hq,
    "verification_stdout": run_script("_verify_burnout_hq.py", s_burnout_hq),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "critical",
    "title": "Depression high-quality extremes fall outside the cited five, and the 77% ceiling is a subgroup sum",
    "headline": "The high-quality depression range is built from studies outside the named set, and its top value is impossible as an overall rate",
    "summary": "Section 3.7 names five high-quality depression studies [44,47,57,63,64], but then takes its lowest and highest values from studies [45] and [65], neither of which is in the five. Study [65] reports major depression in 65.8% of its anxiety-disorder group and 11.2% of its no-anxiety group, so any whole-sample rate must lie between those values; the reported 77% is simply their sum and exceeds the higher subgroup rate.",
    "impact_tier": "critical",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "anchors": [
        anchor("five studies [44,47,57,63,64] reported the", "Section 3.7, five named high-quality depression studies"),
        anchor("lowest prevalence in this category was 4% [45] and the highest category was 77% [65].", "Section 3.7, depression low and high values with their references"),
        anchor("65.8% major depression in the", "Table A2, Jones-Rincon et al. [65] row"),
        anchor("anxiety group and 11.2% major", "Table A2, Jones-Rincon et al. [65] row"),
        anchor("10 (4%) clinical depression.", "Table A2, Proctor et al. [45] row"),
    ],
    "math_or_logic_trace": "Set check: the five named studies are {44,47,57,63,64}, but the extremes are attributed to {45,65} — both outside the set, so the range does not describe the five studies just named. For study [65], Table A2 reports major depression in 65.8% of the anxiety-disorder group and 11.2% of the no-anxiety group. Any whole-sample rate is a weighted average of disjoint subgroup rates and must lie between 11.2% and 65.8%; the reported 77% equals the unweighted sum 65.8+11.2 and exceeds the higher subgroup rate, so it cannot be that study's overall depression prevalence.",
    "verification_script": s_depression_hq,
    "verification_stdout": run_script("_verify_depression_hq.py", s_depression_hq),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Overall burnout and depression medians lie above both of their own period medians",
    "headline": "The overall burnout and depression medians lie above both of their own period medians",
    "summary": "Section 3.4 reports an overall burnout median of 28.8%, above both the 2020-2022 median (27.6%) and the pre-2020 median (25.09%), and Section 3.6 reports an overall depression median of 30.7%, above both period medians (23.5% and 24.1%). When two periods split the same studies, the combined median must fall between the period medians, so these overall medians cannot describe the same sets of values as the period medians. The stress and anxiety medians do satisfy this check.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("to a high of 70.9% [48], with a median of 28.8% (Table A1). The lowest, highest and", "Section 3.4, overall burnout median"),
        anchor("respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median", "Section 3.4, burnout 2020-2022 median"),
        anchor("2.81%, 63.43% [7] and 25.09%.", "Section 3.4, burnout prevalence to 2019"),
        anchor("with a median of 30.7%. The lowest, highest, and median depression prevalences from", "Section 3.6, overall depression median"),
        anchor("and 23.5%. Similarly, the lowest, highest and median depression prevalences up until 2019", "Section 3.6, depression 2020-2022 median"),
        anchor("were, respectively, 0.7% [28], 85% [60] and 24.1%.", "Section 3.6, depression prevalence to 2019"),
    ],
    "math_or_logic_trace": "Burnout: overall median 28.8% exceeds both period medians (2020-2022: 27.6%; to 2019: 25.09%). Depression: overall median 30.7% exceeds both period medians (23.5% and 24.1%). When two periods partition the same set of study values, at least half of all values lie at or below their own period median, hence at or below the larger period median, so the combined median must fall between the two period medians. Both overall medians violate that bound (the script also confirms the bound in 20,000 randomised splits), while the stress and anxiety medians in Sections 3.3 and 3.5 satisfy it. At minimum, the overall and period medians cannot all summarise the same partitioned values as presented.",
    "verification_script": s_median_partition,
    "verification_stdout": run_script("_verify_median_partition.py", s_median_partition),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Stress ranges mix severe-only subsets and a below-average share with overall stress rates",
    "headline": "Stress ranges mix severe-only subsets with overall stress prevalence",
    "summary": "In Section 3.3, the 6.0% stress minimum is a severe-to-highly-severe subset, the pre-2020 minimum of 7.0% is the severe subset of a study whose overall stress rate is 32.3% (25.3% + 7.0%), and the 2020-2022 maximum of 66.0% is a share of teachers below average on stress, depression and anxiety. Comparing those values with a 100% any-level occupational-stress maximum mixes severity subsets and a below-average share with overall prevalence.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("6.0% to 100% [28,40], with a median of about 32.5%. In addition, the lowest, highest and", "Section 3.3, overall stress range"),
        anchor("respectively, 6.0% [40], 66.0% [41] and 10.7%. Similarly, the lowest, highest and median", "Section 3.3, stress prevalences 2020-2022"),
        anchor("during the COVID-19 pandemic reported a 6.0% prevalence of severe to highly severe", "Section 3.3, description of the 6.0% value from study [40]"),
        anchor("a 32.3% prevalence of", "Section 3.3, overall stress prevalence in study [42], whose severe subset is 7.0%"),
        anchor("teachers below average for the three dimensions", "Table A1, Genoud et al. [41] row (the 66% value)"),
        anchor("7.0% [42], 100% [28] and 33.9%.", "Section 3.3, stress prevalences up until 2019"),
    ],
    "math_or_logic_trace": "Three of the four Section 3.3 extremes are not overall stress prevalences. The 6.0% minimum [40] is described in the same section as severe-to-highly-severe stress only. The pre-2020 minimum 7.0% [42] is the severe subset of Othman et al.'s 32.3% overall rate (25.3% mild-to-moderate + 7.0% severe = 32.3%). The 2020-2022 maximum 66.0% [41] is Genoud et al.'s share below average on stress/depression/anxiety in Table A1 — the opposite end of the scale — while the 100% maximum [28] is any-level occupational stress. The range therefore compares incompatible quantities.",
    "verification_script": s_stress_all,
    "verification_stdout": run_script("_verify_stress_all.py", s_stress_all),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Burnout ranges use a low-burnout share as the pre-2020 maximum and one study's severity shares as the post-2020 range",
    "headline": "Burnout ranges use a low-burnout share as the pre-2020 maximum",
    "summary": "In Section 3.4, the pre-2020 burnout maximum of 63.43% is Shukla et al.'s low-depersonalisation share (20% high + 16.56% average + 63.43% low), and the overall minimum of 2.81% is a narrow category requiring average burnout on all three dimensions at once. The 2020-2022 range is likewise built from one study's severity shares: 3.1% severe and 70.9% moderate in Pohl et al. (26.0% mild + 70.9% moderate + 3.1% severe = 100%).",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("teachers [47], with the burnout prevalence at all levels ranging from a low of 2.81% [7]", "Section 3.4, overall burnout range"),
        anchor("2.81%, 63.43% [7] and 25.09%.", "Section 3.4, burnout prevalences to 2019"),
        anchor("DP: 20% high burnout, 16.56% average, and", "Table A1, Shukla et al. [7] row, depersonalisation partition"),
        anchor("63.43% low.", "Table A1, Shukla et al. [7] row, depersonalisation partition"),
        anchor("2.81% average burnout on all 3 sub-scales and", "Table A1, Shukla et al. [7] row, joint three-dimension category"),
        anchor("respectively, 3.1% [48], 70.9% [48] and 27.6%. Similarly, the lowest, highest and median", "Section 3.4, burnout prevalences 2020-2022"),
        anchor("26.0% mild, 70.9% moderate,", "Table A1, Pohl et al. [48] row"),
        anchor("and 3.1% severe burnout.", "Table A1, Pohl et al. [48] row"),
    ],
    "math_or_logic_trace": "In Table A1, Shukla et al.'s [7] depersonalisation partition is 20% high + 16.56% average + 63.43% low (=100%): the 63.43% that Section 3.4 calls the highest pre-2020 burnout prevalence is the low-burnout share. The 2.81% called the overall low is the narrow joint category 'average on all 3 sub-scales', not a study-level burnout prevalence. For 2020-2022, the stated minimum (3.1% [48]) and maximum (70.9% [48]) are respectively the severe and moderate shares of Pohl et al.'s single severity partition (26.0% mild + 70.9% moderate + 3.1% severe = 100%), so the 'range across studies' is created inside one study.",
    "verification_script": s_burnout_all,
    "verification_stdout": run_script("_verify_burnout_all.py", s_burnout_all),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Anxiety minimum is a share reporting increased anxiety, not a prevalence, and other extremes are subsets or a below-average share",
    "headline": "The anxiety minimum is a share reporting increased anxiety, not anxiety prevalence",
    "summary": "In Section 3.5, the 4.9% anxiety minimum is the share of teachers reporting increased anxiety from baseline, not a prevalence, and it falls below both period minima. The other extremes are also subsets: 7.0% is a severe-only category within a 67.5% overall anxiety rate, 10.5% is non-refugee teachers at severe level, and the 66.0% maximum is a below-average share from Genoud et al.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("The anxiety symptoms prevalence ranged from 4.9% to 68.0% [42,56], with a median prevalence of 26.0%.", "Section 3.5, overall anxiety range"),
        anchor("only 4.9% of teachers reported an increase in anxiety levels from the baseline", "Section 3.5, description of the 4.9% value"),
        anchor("were, respectively, 7.0% [28], 68.0% [42]", "Section 3.5, anxiety prevalences to 2019"),
        anchor("anxiety was (17.6%, 23.2%, 7.0%", "Table A2, Desouky et al. [28] row, anxiety severity categories"),
        anchor("teachers below average for the three dimensions", "Table A1, Genoud et al. [41] row (the 66% value used as the 2020-2022 anxiety maximum)"),
        anchor("ranges. 10.5% nonrefugees", "Table A2, Gosnell et al. [57] row, non-refugee severe anxiety value"),
    ],
    "math_or_logic_trace": "The 4.9% overall minimum is, in Section 3.5's own words, the share of teachers reporting an increase in anxiety from baseline — a change measure, not the prevalence of anxiety — and it sits below both stated period minima (10.5% and 7.0%), which a partitioned overall minimum cannot do. The pre-2020 minimum 7.0% [28] is Desouky et al.'s severe-only category (17.6+23.2+7.0+19.7 = 67.5%, their overall anxiety rate). The 2020-2022 maximum 66.0% [41] is Genoud et al.'s below-average share, and the 2020-2022 minimum 10.5% [57] is the non-refugee subgroup's severe-level rate (refugees: 41.2% at the same level).",
    "verification_script": s_anxiety_all,
    "verification_stdout": run_script("_verify_anxiety_all.py", s_anxiety_all),
    "related_flag_ids": [],
})

tickets.append({
    "violation_type": "citation_misrepresentation",
    "severity": "high",
    "title": "Depression range endpoints are severe-only categories and subgroup rates, not overall prevalence",
    "headline": "Depression range endpoints are severe-only and subgroup rates, not overall prevalence",
    "summary": "In Section 3.6, the 0.6% depression minimum is Pohl et al.'s severe-only category (about 63% of that sample had some depression), and the pre-2020 minimum of 0.7% is likewise severe-only within a 23.2% overall rate. At the top end, 85% is a share within teachers identified as burned out and 85.7% is a severe rating within the 'languishing' subgroup, so neither maximum is a whole-sample depression prevalence.",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "anchors": [
        anchor("The prevalence of depression among teachers ranged from 0.6% to 85.7% [48,59],", "Section 3.6, overall depression range"),
        anchor("mild depression, 3.5% had moderate, and 0.6% had severe depression. [48]. Another study", "Section 3.6, Pohl et al. [48] severity partition"),
        anchor("were, respectively, 0.7% [28], 85% [60] and 24.1%.", "Section 3.6, depression prevalences to 2019"),
        anchor("teachers was (19.7%, 2.8% and", "Table A2, Desouky et al. [28] row, depression severity categories"),
        anchor("mainly for major depression (85%) [60].", "Section 3.9, 85% figure within teachers identified as burned out"),
        anchor("A severe rating of depression was also reported by 85.7% of", "Section 3.6, Capone and Petrillo [59] languishing subgroup"),
    ],
    "math_or_logic_trace": "Both overall extremes are category or subgroup rates, not whole-sample prevalences. The 0.6% minimum [48] is Pohl et al.'s severe-only category (none 37.1% + mild 58.9% + moderate 3.5% + severe 0.6% = 100%; about 63% had some depression). The pre-2020 minimum 0.7% [28] is Desouky et al.'s severe-only category (19.7+2.8+0.7 = 23.2%, their overall rate). The pre-2020 maximum 85% [60] is the mainly-major-depression share among teachers identified as burned out, and the overall/post-2020 maximum 85.7% [59] is the severe rating within the 'languishing' subgroup, whose sample also contains a 'flourishing' group — so neither maximum is a whole-sample prevalence.",
    "verification_script": s_depression_all,
    "verification_stdout": run_script("_verify_depression_all.py", s_depression_all),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed the Section 3.7 high-quality medians from the cited studies' Table A1/A2 values: anxiety (38% and 41.2%, median 39.6%) checks out, while stress (8.3%, 76%, 87.1%) gives 76% rather than the reported 67.0%, and neither 74% nor 60.9% appears as a Table A1 value for the cited burnout trio [25,46,47].",
        "Traced every Section 3.3-3.6 overall and period extreme (2020-2022 and up until 2019) for stress, burnout, anxiety and depression to its named study row in Table A1 or Table A2 and to the severity-category or subgroup wording for the same study in the text.",
        "Tested whether each overall median falls between its two period medians: stress (32.5% within 10.7%-33.9%) and anxiety (26.0% within 26.0%-38.9%) pass; burnout (28.8% vs 27.6% and 25.09%) and depression (30.7% vs 23.5% and 24.1%) fail.",
        "Checked severity-partition sums quoted for the cited studies (for example Pohl et al. burnout 26.0+70.9+3.1=100 and Desouky et al. anxiety categories summing to their 67.5% overall rate) to confirm which category each range extreme actually represents.",
        "Triaged the deterministic sample-size flag (308 to 10): 308 is the Genoud et al. sample size in Table A1 and 10 is a count of studies reporting three outcomes in Section 3.1, so it is not a review-level sample drift and no ticket was opened for it.",
        "Verified every quoted anchor character-for-character against the paper text and appendix tables, and confirmed no replication files were present to audit.",
    ],
}

out = ROOT / "analysis/pkt_dbbc9926b48f_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("wrote", out, "tickets:", len(tickets))
