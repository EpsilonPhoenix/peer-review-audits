import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_51922e734367/data/papers/10_1126_science_aba1510_be5d0a48bc")
paper_text = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")

SCRIPT1 = """# Numbers from Table 1 of Podgorski & Berg (2020), held-out test set at cutoff 0.50:
# TN=7710, FP=1394, FN=555, TP=2037.
# Raising a cutoff can only shrink the predicted-positive set, so sensitivity
# cannot rise and specificity cannot fall when the cutoff increases.
TN, FP, FN, TP = 7710, 1394, 555, 2037
sensitivity_050 = TP / (TP + FN)
specificity_050 = TN / (TN + FP)
gap_050 = specificity_050 - sensitivity_050
print(f"sensitivity at cutoff 0.50 = {sensitivity_050:.6f}")
print(f"specificity at cutoff 0.50 = {specificity_050:.6f}")
print(f"specificity - sensitivity at cutoff 0.50 = {gap_050:.6f}")
print("At any cutoff above 0.50 (including 0.57): sensitivity <= 0.785880 and specificity >= 0.846880")
print("Therefore specificity - sensitivity >= 0.061001, so they cannot be equal above 0.50 on the held-out test set.")
assert sensitivity_050 < specificity_050
"""

SCRIPT2 = """# Reported endpoints from the Results text: 94 million (strict cutoff 0.72)
# and 220 million (looser cutoff 0.57). Figure 4 likewise shows less affected
# land at 0.72 (0.8%) than at 0.57 (3.7%).
# Estimator described in the text: keep only cells with probability p above the
# cutoff, then multiply each kept cell's groundwater-using population by p.
# The unweighted population in kept cells equals reported / (average p among
# kept cells), and that average p lies between the cutoff and 1.
for reported_million, cutoff in [(94, 0.72), (220, 0.57)]:
    upper = reported_million / cutoff
    print(f"reported={reported_million} million at cutoff {cutoff}: unweighted risk-area population is between {reported_million} and {upper:.2f} million")
print("Illustrative single cell with 100 groundwater-using residents:")
print("  p=0.56 (below 0.57 cutoff): counted=0, p-weighted amount=56.00")
print("  p=0.57 (at 0.57 cutoff): counted=57.00, unweighted risk-area residents=100")
print(f"Ratio of reported endpoints 220/94 = {220/94:.4f}")
"""

SCRIPT3 = """# Table 1 held-out counts at cutoff 0.50: TN=7710, FP=1394, FN=555, TP=2037.
# PPV = share of predicted-high cells that are truly high.
# NPV = share of predicted-low cells that are truly low.
# Both depend on prevalence (the share truly high) through Bayes' rule.
TN, FP, FN, TP = 7710, 1394, 555, 2037
sensitivity = TP / (TP + FN)
specificity = TN / (TN + FP)
exact_sample_prevalence = (TP + FN) / (TN + FP + FN + TP)

def ppv_npv(prevalence):
    ppv = sensitivity * prevalence / (sensitivity * prevalence + (1 - specificity) * (1 - prevalence))
    npv = specificity * (1 - prevalence) / (specificity * (1 - prevalence) + (1 - sensitivity) * prevalence)
    return ppv, npv

print(f"sensitivity={sensitivity:.6f} specificity={specificity:.6f}")
ppv, npv = ppv_npv(exact_sample_prevalence)
print(f"exact sample prevalence={exact_sample_prevalence:.6f}: PPV={ppv:.4f}, NPV={npv:.4f}")
for prevalence in [0.22, 0.10, 0.05, 0.037, 0.01]:
    ppv, npv = ppv_npv(prevalence)
    print(f"prevalence={prevalence:.3f}: PPV={ppv:.4f}, NPV={npv:.4f}")
print("PPV and NPV move far apart as prevalence falls, so an equality found at the sample prevalence does not transfer to other prevalences.")
"""

SCRIPT4 = """# Abstract: Asia = 94% of the affected population.
# Results: South Asia = 85-90% of the 94-220 million total.
# Discussion: China alone = 4.3-12.1 million. China is in Asia but not in South Asia.
# The smaller China/total figures belong to the stricter (0.72) scenario and the
# larger figures to the looser (0.57) scenario, because a stricter cutoff keeps a
# subset of the cells kept by a looser cutoff.
# Asia share must therefore be at least (South Asia + China) / global total.
for label, total, china in [("strict-cutoff scenario", 94, 4.3), ("loose-cutoff scenario", 220, 12.1)]:
    for south_asia_share in [0.85, 0.90]:
        minimum_asia_share = (south_asia_share * total + china) / total * 100
        print(f"{label}: total={total}M China={china}M SouthAsiaShare={south_asia_share:.2f} -> minimum Asia share={minimum_asia_share:.2f}%")
print("The 90% South Asia scenario gives a minimum Asia share above the stated 94% in both scenarios, before adding any other Asian countries.")
"""

def run_script(s):
    r = subprocess.run([sys.executable, "-c", s], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout.rstrip("\n")

def anchor(quote, location, kind="text"):
    assert quote in paper_text, f"ANCHOR NOT FOUND: {quote!r}"
    return {"exact_quote": quote, "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

tickets = []

# Ticket 1
s1 = SCRIPT1
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Risk cut-offs tuned on the full data cannot be reproduced on held-out data",
    "headline": "The two risk thresholds were chosen using the same measurements used to train the model, not on unseen test measurements.",
    "impact_tier": "major",
    "summary": "The paper chooses probability cut-offs of 0.57 and 0.72 from the full combined training-and-test data, and Figure 4 describes 0.57 as the point where sensitivity and specificity are equal on that full data. On the held-out test data in Table 1, however, sensitivity at a 0.50 cut-off is 0.786 while specificity is 0.847. Raising a cut-off can only lower sensitivity and raise specificity, so at 0.57 on held-out data sensitivity must be at most 0.786 and specificity at least 0.847: the two cannot be equal there. Thresholds fitted to measurements the model has already seen therefore do not describe held-out performance, and the 94-220 million population figures built on those thresholds inherit that problem.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from", "Results: Regions and populations at risk"),
        anchor("the PPV-NPV comparison were found using the full dataset (combined training and test", "Results: Regions and populations at risk"),
        anchor(">10 μg/L using probability cutoffs of (a) 0.57, at which sensitivity and specificity are equal", "Figure 4 caption"),
        anchor("(inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are", "Figure 4 caption"),
        anchor("0.79) and low values (specificity: 0.85) at a probability cutoff of 0.50.", "Results: Random forest modeling"),
        anchor("Sensitivity: 0.79", "Table 1", "table"),
        anchor("Specificity: 0.85", "Table 1", "table"),
    ],
    "math_or_logic_trace": "Table 1 held-out counts (TN=7710, FP=1394, FN=555, TP=2037) give sensitivity = 2037/2592 = 0.785880 and specificity = 7710/9104 = 0.846880 at cutoff 0.50, a gap of 0.061001 with specificity higher. For any higher cutoff the predicted-positive set shrinks, so true positives cannot increase (sensitivity cannot rise above 0.785880) and false positives cannot increase (specificity cannot fall below 0.846880). Hence at cutoff 0.57 sensitivity <= 0.785880 < 0.846880 <= specificity on held-out data: equality is impossible above 0.50. The stated equality at 0.57 was obtained on the full training-plus-test data, where most points were already seen in training, so it is an in-sample artefact that need not (and by this bound, does not) hold out of sample. Both population endpoints are defined by these in-sample cut-offs.",
    "verification_script": s1,
    "verification_stdout": run_script(s1),
    "related_flag_ids": [],
})

# Ticket 2
s2 = SCRIPT2
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "Truncating then probability-weighting double-discounts the population count",
    "headline": "People are discounted twice: cells below a threshold count as zero, and cells above it are only partly counted.",
    "impact_tier": "major",
    "summary": "For each 1-square-kilometre cell the authors first discard every cell at or below the 0.57 or 0.72 cut-off, then multiply the population of each remaining cell by that cell's modelled probability (and by the household groundwater-use share). The result is neither the number of groundwater-using people living in cells above the cut-off, which would count those cells in full, nor the expected exposed population summed over all cells, which would keep the probability weighting but drop the cut-off. From the paper's own endpoints, the unweighted population in the kept cells could be as high as 94/0.72 = 130.6 million at the strict cut-off and 220/0.57 = 386.0 million at the looser cut-off, even before adding discarded cells just below a cut-off. The procedure also equates the share of trees voting 'high' for a cell with the fraction of the aquifer inside that cell that is contaminated, two different quantities.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("the probability of the concentration of arsenic in groundwater in a given 1 km2 cell exceeding", "Results: Random forest modeling"),
        anchor("are simply the average of the votes or predictions of high or low values of each of the 10,001", "Results: Random forest modeling"),
        anchor("probability as a first-order approximation of the proportion of an aquifer in that cell", "Results: Regions and populations at risk"),
        anchor("containing high arsenic concentrations. Only cells exceeding the probability threshold (i.e.", "Results: Regions and populations at risk"),
        anchor("0.57 or 0.72) were considered. The global estimate of 94-220 million people potentially", "Results: Regions and populations at risk"),
        anchor("Figure 4: Population in risk areas potentially containing aquifers with arsenic concentrations", "Figure 4 caption"),
    ],
    "math_or_logic_trace": "Let G be a cell's groundwater-using population and p its modelled probability. The described estimator is sum over cells with p>threshold of G*p. Estimand (a), people in risk-area cells, is sum over p>threshold of G, which is larger by factor 1/(mean p among kept cells), with mean p in [threshold,1]; hence unweighted totals lie in [reported, reported/threshold]: [94, 130.56] million at 0.72 and [220, 385.96] million at 0.57. Estimand (b), expected exposed people over all cells, is sum over all cells of G*p, which exceeds the estimator by the discarded contributions from cells with 0<p<=threshold (e.g. a 100-person cell at p=0.56 contributes 56 in expectation but 0 here, while a cell at p=0.57 contributes 57 instead of its 100 residents). The estimator therefore understates both natural estimands. Separately, p is defined in the text both as the probability that a cell's concentration exceeds 10 micrograms per litre and as the average vote of 10,001 trees given that cell's predictors; neither definition is a measured within-cell fraction of aquifer volume.",
    "verification_script": s2,
    "verification_stdout": run_script(s2),
    "related_flag_ids": [],
})

# Ticket 3
s3 = SCRIPT3
tickets.append({
    "violation_type": "math_derivation_error",
    "severity": "high",
    "title": "The 0.72 cut-off rests on a prevalence-specific equality that does not transfer to the global map",
    "headline": "One threshold depends on how common high arsenic was in the compiled study sample, which is not the same as its frequency across all land.",
    "impact_tier": "major",
    "summary": "The 0.72 cut-off was selected as the point where the positive predictive value (of cells predicted high, the share truly high) equals the negative predictive value (of cells predicted low, the share truly low) in the compiled dataset. Both quantities depend strongly on prevalence, the share of truly high cells: at the dataset prevalence of about 22% and the Table 1 sensitivity and specificity, the values are 0.59 and 0.93 at a 0.50 cut-off, but if prevalence were 10% they would be about 0.36 and 0.97, and at 5% about 0.21 and 0.99, even with the model's sensitivity and specificity unchanged. The compiled measurements come from studies of known and suspected areas rather than a representative sample of global land cells, so an equality tuned to that sample prevalence gives no reason to expect equality, or a meaningful risk boundary, when the cut-off is applied to every 1-square-kilometre cell on Earth. The lower endpoint of the headline range, 94 million, is defined by this cut-off.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("of only 22% in the dataset, the model performs well in predicting both high values (sensitivity:", "Results: Random forest modeling"),
        anchor("Probability threshold values of 0.57 from the sensitivity-specificity comparison and 0.72 from", "Results: Regions and populations at risk"),
        anchor("the PPV-NPV comparison were found using the full dataset (combined training and test", "Results: Regions and populations at risk"),
        anchor("(inset) as applied to the full (training and test) dataset, and (g) 0.72, at which PPV and NPV are", "Figure 4 caption"),
        anchor("Positive Predictive Value: 0.59", "Table 1", "table"),
        anchor("Negative Predictive Value: 0.93", "Table 1", "table"),
        anchor("Prevalence: 0.22", "Table 1", "table"),
    ],
    "math_or_logic_trace": "With sensitivity Se=0.785880 and specificity Sp=0.846880 from Table 1, Bayes' rule gives PPV = Se*pi/[Se*pi+(1-Sp)(1-pi)] and NPV = Sp(1-pi)/[Sp(1-pi)+(1-Se)pi] as functions of prevalence pi. At the exact sample prevalence pi=2592/11696=0.221614 this reproduces Table 1 (PPV=0.5937, NPV=0.9328). Holding Se and Sp fixed, pi=0.10 gives PPV=0.3632, NPV=0.9727; pi=0.05 gives 0.2127 and 0.9869; pi=0.037 gives 0.1647 and 0.9904. The PPV-NPV gap therefore widens dramatically as prevalence falls, and the cut-off at which PPV=NPV shifts with pi. The 0.72 value was found on the full compiled dataset (sample prevalence about 0.22), so its defining equality is a property of that sample mix, not of global cells, whose high-arsenic prevalence the study-sample mix does not estimate.",
    "verification_script": s3,
    "verification_stdout": run_script(s3),
    "related_flag_ids": [],
})

# Ticket 4
s4 = SCRIPT4
tickets.append({
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Regional shares (94% Asia vs 85-90% South Asia plus China) are inconsistent at face value",
    "headline": "The stated regional shares cannot all be right at the same time.",
    "impact_tier": "minor",
    "summary": "The abstract states that 94% of the potentially exposed population is in Asia, the Results text states that 85-90% is in South Asia, and the Discussion gives China alone at 4.3-12.1 million people. China is in Asia but not in South Asia, so Asia's share must be at least South Asia plus China. In whichever cut-off scenario South Asia accounts for 90% of the total, South Asia plus China alone reaches at least 94.6% of the 94 million strict-cut-off total (China 4.3 million) or 95.5% of the 220 million loose-cut-off total (China 12.1 million), already above the stated 94% for all of Asia before counting Southeast or Central Asia. At least one of the regional percentages therefore needs correction, although this does not by itself change the global total.",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
        anchor("concentrations in groundwater, the vast majority being in Asia (94%). Since groundwater is", "Abstract"),
        anchor("The resulting global arsenic risk assessment indicates that approximately 94-220 million", "Results: Regions and populations at risk"),
        anchor("people around the world (of which 85-90% are in South Asia) are potentially exposed to high", "Results: Regions and populations at risk"),
        anchor("case, for example, in a previous study of China that estimated 19.6 million people being", "Discussion"),
        anchor("affected in the country(21), whereas our estimate is considerably lower at 4.3-12.1 million.", "Discussion"),
    ],
    "math_or_logic_trace": "China figures pair monotonically with global totals: the stricter 0.72 cut-off keeps a subset of cells, so its scenario is the 94 million total with the smaller China figure 4.3 million, and the looser 0.57 scenario is 220 million with China 12.1 million. South Asia is a subset of Asia and China is disjoint from South Asia, so for a scenario with South Asia share s, Asia share >= s + China/total. At s=0.90: strict scenario >= 0.90 + 4.3/94 = 0.9457 (94.57%); loose scenario >= 0.90 + 12.1/220 = 0.9550 (95.50%). Both exceed the abstract's 94% Asia share, and any Southeast/Central Asian population only increases the Asia share further. (At s=0.85 the corresponding minima are 89.57% and 90.50%, shown in the script output for completeness.)",
    "verification_script": s4,
    "verification_stdout": run_script(s4),
    "related_flag_ids": [],
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed sensitivity, specificity, balanced accuracy, prevalence, positive and negative predictive values, and overall accuracy from the Table 1 held-out confusion-matrix counts (TN 7710, FP 1394, FN 555, TP 2037) and confirmed they match the reported rounded values.",
        "Tested the stated 0.57 sensitivity-equals-specificity cut-off against the held-out Table 1 metrics using the monotonic effect of raising a probability cut-off (standalone script in the first ticket).",
        "Recomputed positive and negative predictive values across prevalences from 22% down to 1% using the Table 1 sensitivity and specificity to test whether the 0.72 PPV-equals-NPV cut-off transfers beyond the compiled sample (standalone script in the third ticket).",
        "Bounded the effect of discarding cells at or below the cut-off and then multiplying kept cells by their modelled probability, using the reported 94 and 220 million endpoints and the 0.72 and 0.57 cut-offs (standalone script in the second ticket).",
        "Checked the regional arithmetic linking the abstract's 94% Asia share, the Results text's 85-90% South Asia share, and the Discussion's 4.3-12.1 million estimate for China under both cut-off scenarios (standalone script in the fourth ticket).",
        "Summed the Figure 3 continent shares for affected population (94 + 1.6 + 0.6 + 3.7 + 0.01 + 0.2 = 100.11%) and for affected land area (64 + 14 + 10 + 9 + 2 + 1 = 100%) and judged the population excess to be rounding only, so no ticket was opened for it.",
        "Reviewed the household groundwater-use procedure and the FAO AQUASTAT fallback sensitivity statement (setting fallback-country rates to 0% and 100% changing global figures by about 0.1%) in the Results text; the country-level inputs needed to reproduce that sensitivity calculation are in the supplementary population tables, which are not reproduced in the main text, and no arithmetic contradiction could be derived from the main text alone, so no ticket was opened on that basis.",
        "Noted the stated assumption of uniform urban and rural groundwater-use rates within each country and the authors' own caveat that the uncertainties of these rates are unknown; this is disclosed in the paper and could not be quantified from the main text, so it is recorded here rather than opened as a verified numeric flaw.",
        "Checked the deterministic forensics summary (9 checks run, 0 flags) and found no flagged items requiring triage in this scope.",
    ],
}

out = ROOT / "analysis/pkt_3c39c869382a_submission.json"
out.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"wrote {out}")
for t in tickets:
    print("===STDOUT===", t["title"])
    print(t["verification_stdout"])
