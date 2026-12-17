import json, pathlib, io, contextlib

root = pathlib.Path("/tmp/apr-swarm-work/paper_044d93d342be/data/papers/arxiv_2303_10130_ca0779ceaf")
paper = (root / "parsed/paper.md").read_text()

def anchor(q, loc, kind):
    assert q in paper, f"ANCHOR NOT FOUND: {q!r}"
    return {"exact_quote": q, "location": loc, "source_kind": kind, "file_path": "parsed/paper.md"}

def run(script):
    assert "open(" not in script and "parsed/" not in script
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        exec(script, {})
    return buf.getvalue().rstrip("\n")

script1 = r"""# Hardcoded numbers printed in the paper.
# Agreement comparison table cells (GPT-4 Rubric 1 vs Human):
#   direct measure (E1 only): agreement 80.8%, Pearson 0.223
#   middle measure (E1 + 0.5*E2): agreement 65.6%, Pearson 0.591
#   full measure (E1 + E2): agreement 82.1%, Pearson 0.654
# GPT-4 Rubric 1 vs GPT-4 Rubric 2 on the direct measure: Pearson 0.611
# Summary table, task-level rows:
#   direct measure: Human mean 0.15, GPT-4 mean 0.14
#   full measure:   Human mean 0.47, GPT-4 mean 0.56
import math, itertools

cats = ["E0", "E1", "E2"]
def transformed(cat, gamma):
    if gamma == "direct":
        return 1.0 if cat == "E1" else 0.0
    if gamma == "middle":
        return 1.0 if cat == "E1" else (0.5 if cat == "E2" else 0.0)
    return 0.0 if cat == "E0" else 1.0

print("Which label pairs count as agreeing, by measure:")
for gamma in ["direct", "middle", "full"]:
    pairs = [(h, g) for h, g in itertools.product(cats, cats)
             if transformed(h, gamma) == transformed(g, gamma)]
    print(gamma, "agreeing pairs:", pairs)
print("Middle-measure mapping is 0 / 0.5 / 1, all distinct, so middle")
print("agreement (65.6%) is exact label agreement. Direct agreement also")
print("counts E0-vs-E2 pairs; full agreement also counts E1-vs-E2 pairs.")
print()

def binary_stats(p_human, p_gpt, agreement):
    chance = p_human * p_gpt + (1 - p_human) * (1 - p_gpt)
    kappa = (agreement - chance) / (1 - chance)
    both = (agreement - 1 + p_human + p_gpt) / 2
    phi = (both - p_human * p_gpt) / math.sqrt(
        p_human * (1 - p_human) * p_gpt * (1 - p_gpt))
    return chance, kappa, phi

for label, ph, pg, agree, printed_r in [
    ("direct", 0.15, 0.14, 0.808, 0.223),
    ("full", 0.47, 0.56, 0.821, 0.654),
]:
    chance, kappa, phi = binary_stats(ph, pg, agree)
    print(label + f": chance_agreement={chance:.4f} kappa={kappa:.4f} "
          f"implied_phi={phi:.4f} printed_Pearson={printed_r}")

# Middle measure is three-valued (0, 0.5, 1). Category shares follow from
# the task-level direct and full means: E1 = direct, E2 = full - direct,
# E0 = 1 - full.
human_shares = [1 - 0.47, 0.47 - 0.15, 0.15]
gpt_shares = [1 - 0.56, 0.56 - 0.14, 0.14]
chance_mid = sum(h * g for h, g in zip(human_shares, gpt_shares))
kappa_mid = (0.656 - chance_mid) / (1 - chance_mid)
print(f"middle: human_shares_E0_E2_E1={human_shares} gpt_shares={gpt_shares}")
print(f"middle: chance_agreement={chance_mid:.4f} kappa={kappa_mid:.4f}")

# Rounding cannot rescue the direct measure: the printed means are given
# to two decimals and agreement to one decimal place.
kappas = []
for i in range(11):
    ph = 0.145 + i * 0.001
    for j in range(11):
        pg = 0.135 + j * 0.001
        for agree in [0.8075, 0.808, 0.8085]:
            _, k, _ = binary_stats(ph, pg, agree)
            kappas.append(k)
print(f"direct kappa over all rounding corners: min={min(kappas):.4f} max={max(kappas):.4f}")
print(f"direct Pearson gap GPT-vs-GPT (0.611) minus Human-vs-GPT (0.223) = {0.611 - 0.223:.3f}")
"""

script2 = r"""# Sample rows printed in the paper's first table, hardcoded.
# Each row: occupation, shared detailed work activity (DWA), job-specific task.
rows = [
    ("Computer Systems Engineers/Architects",
     "Monitor computer system performance to ensure proper operation.",
     "Monitor system operation to detect potential problems."),
    ("Acute Care Nurses",
     "Operate diagnostic or therapeutic medical instruments or equipment.",
     "Set up, operate, or monitor invasive equipment and devices."),
    ("Gambling Cage Workers",
     "Execute sales or other financial transactions.",
     "Cash checks and process credit card advances for patrons."),
    ("Online Merchants",
     "Execute sales or other financial transactions.",
     "Deliver e-mail confirmation of completed transactions and shipment."),
    ("Kindergarten Teachers, Except Special Education",
     "--",
     "Involve parent volunteers and older students in children's activities."),
    ("Elementary School Teachers, Except Special Education",
     "--",
     "Involve parent volunteers and older students in children's activities."),
]

# The table caption itself states the expectations for the shared-DWA pair:
gambling = rows[2]
online = rows[3]
print(f"Row 3 occupation: {gambling[0]}")
print(f"Row 4 occupation: {online[0]}")
print(f"Same DWA text: {gambling[1] == online[1]}")
print(f"DWA text: {gambling[1]}")
print("Caption expectation: Gambling Cage Workers do this in person,")
print("using some physicality; Online Merchants do it solely with a computer.")
print("A single occupation-blind DWA label copied to both tasks must give")
print("the same label to an in-person physical task and a computer-only task,")
print("so it cannot match the caption's different expectation for both.")
print()

no_dwa = [r for r in rows if r[1] == "--"]
print(f"Sample rows with no DWA at all: {len(no_dwa)} of {len(rows)}")
for r in no_dwa:
    print("no-DWA row occupation:", r[0])
print(f"Identical task text across those two occupations: {no_dwa[0][2] == no_dwa[1][2]}")
print("For no-DWA tasks there is no DWA label to aggregate, so a direct")
print("task label is unavoidable; the paper never reports what share of")
print("human task labels took that direct route versus the DWA-copy route,")
print("nor how several DWA labels for one task were combined into one.")
"""

script3 = r"""# Hardcoded values printed in the paper's summary-statistics table.
# Occupation-level rows: Human mean, GPT-4 mean
occ_direct = (0.14, 0.14)
occ_middle = (0.30, 0.34)
occ_full = (0.46, 0.55)
# Task-level rows: Human mean, GPT-4 mean
task_direct = (0.15, 0.14)
task_middle = (0.31, 0.35)
task_full = (0.47, 0.56)

print("Results text claims about occupation-level values:")
print("  direct values fall between 0.14 and 0.15")
print("  middle figure is over 30%")
print("  full figure surpasses 50%")
print()
print(f"Table occupation direct (Human, GPT-4) = {occ_direct}")
print("Both round to 0.14 at two decimals, i.e. each lies in [0.135, 0.145);")
print("neither is 0.15. The 0.15 value is the Human task-level direct mean:")
print(f"Table task direct = {task_direct}")
print(f"Table occupation middle = {occ_middle}; Human middle over 0.30? {occ_middle[0] > 0.30}")
print(f"Table occupation full = {occ_full}; Human full surpasses 0.50? {occ_full[0] > 0.50}")
print(f"Table task full = {task_full}; Human task full surpasses 0.50? {task_full[0] > 0.50}")
print("Only the GPT-4 occupation-level full mean (0.55) surpasses 50%.")
print()
print("Discussion text says the software adds 0.42 (GPT-4) and 0.32 (Human)")
print("to the direct mean, and calls 0.14 the mean of the full measure:")
gpt_diff = task_full[1] - task_direct[1]
human_diff = task_full[0] - task_direct[0]
print(f"GPT-4 full-minus-direct (task level) = {task_full[1]} - {task_direct[1]} = {gpt_diff:.2f}")
print(f"Human full-minus-direct (task level) = {task_full[0]} - {task_direct[0]} = {human_diff:.2f}")
print(f"Full-measure means in the table are {task_full} (task) and {occ_full} (occupation),")
print("none of which is 0.14; 0.14 is a direct-measure mean.")
print(f"Software-to-direct ratios: GPT-4 {gpt_diff / task_direct[1]:.2f}, "
      f"Human {human_diff / task_direct[0]:.2f} (both above 2, as claimed)")
"""

out1, out2, out3 = run(script1), run(script2), run(script3)
print("---script1---\n" + out1)
print("---script2---\n" + out2)
print("---script3---\n" + out3)

ticket1 = {
    "violation_type": "other",
    "severity": "high",
    "title": "Agreement table mixes collapsed and exact agreement, overstating human-GPT-4 validation",
    "headline": "People and the computer flag agree much less closely on direct exposure than the paper's 'high agreement' claim suggests",
    "impact_tier": "major",
    "claim_ids": ["C1", "C2"],
    "direction": "weakens",
    "summary": "The comparison table's caption says agreement means the two sides gave the same label (no exposure, direct exposure, or software exposure). But for the same human-versus-computer pair it reports three different agreement rates: 80.8% for the direct measure, 65.6% for the middle (preferred) measure, and 82.1% for the full measure. Those cannot all be exact-label agreement. The middle measure keeps the three labels distinct (0, one-half, 1), so its 65.6% is the exact-label rate; the direct measure also counts \u2018no exposure\u2019 versus \u2018software exposure\u2019 as agreement, and the full measure counts \u2018direct\u2019 versus \u2018software\u2019 as agreement. The paper then describes a \u2018high degree of agreement\u2019 and \u2018similar agreement levels\u2019 between the two labelling routes. That wording does not survive the table's own numbers: allowing for agreement expected by chance from the printed task-level averages, the direct measure's chance-corrected agreement is only about 0.23 (the two sides agree by chance alone about 75% of the time because most tasks are unexposed), the middle measure's is about 0.44, and the direct-measure correlation is 0.223 for human versus computer but 0.611 for the computer against itself under a second wording. The high percentages mostly reflect many jointly unexposed tasks and collapsed categories, not close agreement on which tasks are directly exposed.",
    "anchors": [
        anchor("The agreement score is determined by looking at how often the two groups agree on the annotation (e.g. E0, E1 or E2).", "Agreement comparison table caption", "table"),
        anchor("| GPT-4, Rubric 1; Human | $\\alpha$ | E1 | 80.8% | 0.223 |", "Agreement comparison table, GPT-4 Rubric 1 versus Human, direct-measure row", "table"),
        anchor("|  | $\\beta$ | E1 + .5*E2 | 65.6% | 0.591 |", "Agreement comparison table, GPT-4 Rubric 1 versus Human, middle-measure row", "table"),
        anchor("|  | $\\zeta$ | E1 + E2 | 82.1% | 0.654 |", "Agreement comparison table, GPT-4 Rubric 1 versus Human, full-measure row", "table"),
        anchor("| GPT-4, Rubric 1; GPT-4, Rubric 2 | $\\alpha$ | E1 | 91.1% | 0.611 |", "Agreement comparison table, GPT-4 Rubric 1 versus GPT-4 Rubric 2, direct-measure row", "table"),
        anchor("We observe similar agreement levels in GPT-4 responses and between human and machine evaluations, when aggregated to the task level.", "Introduction, paragraph describing the two labelling routes", "text"),
        anchor("Still, we observe a high degree of agreement between human ratings and GPT-4 ratings at the occupation level concerning overall exposure to LLM systems (see Table \\ref{tab:comparison}, Figure \\ref{two_agreement_figs}).", "Limitations of our methodology - Measuring LLMs with GPT-4", "text"),
        anchor("$\\beta$, which is the sum of E1 and 0.5*E2", "Methods and Data Collection - Exposure, definition of the middle measure", "text"),
        anchor("and (iii) $\\zeta$, the sum of E1 and E2", "Methods and Data Collection - Exposure, definition of the full measure", "text"),
    ],
    "math_or_logic_trace": "Step 1, definitions force different agreement rates. Direct = 1 only for E1, else 0; middle = E1 + 0.5*E2 giving values 0, 0.5, 1 for E0, E2, E1; full = 1 for E1 or E2, else 0. Enumerating all nine label pairs shows middle-measure agreement is exactly raw-label agreement (its mapping is one-to-one), direct-measure agreement additionally counts every E0-versus-E2 pair, and full-measure agreement additionally counts every E1-versus-E2 pair. Hence for one fixed pair of labellers the rates must differ exactly as printed (65.6% exact, 80.8% direct-collapsed, 82.1% full-collapsed), and the caption's exact-label definition only matches the middle row. Step 2, chance correction from the paper's own task-level means (direct: Human 0.15, GPT-4 0.14; full: Human 0.47, GPT-4 0.56). Direct: chance agreement = 0.15*0.14 + 0.85*0.86 = 0.7520, so kappa = (0.808-0.7520)/(1-0.7520) = 0.226, and over every rounding corner of the printed two-decimal means and one-decimal agreement kappa stays within 0.20-0.25. Full: chance = 0.47*0.56 + 0.53*0.44 = 0.4964, kappa = 0.645. Middle: category shares from the same means are Human (E0,E2,E1) = (0.53,0.32,0.15) and GPT-4 = (0.44,0.42,0.14), chance = 0.3886, kappa = (0.656-0.3886)/(1-0.3886) = 0.437. As a coherence control, the binary correlations implied by the printed agreements and means are 0.226 (printed 0.223) and 0.655 (printed 0.654), so the inputs are the paper's own consistent numbers. Step 3, the text claims fail on the direct measure: human-versus-computer Pearson is 0.223 versus 0.611 for the computer's two wordings, a gap of 0.388, not similar levels; and family resemblance is only close for the full measure (0.654 versus 0.680), where E1/E2 disagreements are counted as agreement. The preferred middle measure's exact agreement is 65.6% with kappa about 0.44. Conclusion: \u2018high degree\u2019 and \u2018similar agreement\u2019 overstate the validation; this weakens (but does not by itself overturn) the claimed interchangeability of the human and GPT-4 scores behind the headline exposure shares, hence major rather than critical.",
    "verification_script": script1,
    "verification_stdout": out1,
    "related_flag_ids": [],
}

ticket2 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Human primary scores aggregate occupation-blind activity labels to tasks without reporting how often direct task labels override them",
    "headline": "Human scores built from job-blind activity labels can copy the wrong answer onto job-specific tasks",
    "impact_tier": "major",
    "claim_ids": ["C1", "C2"],
    "direction": "weakens",
    "summary": "The paper's primary human scores were not built by labelling each job's tasks in the job's context. Labellers applied the rubric to shared building-block activities and to only a subset of tasks, and the methods then aggregate the activity labels to the task level before aggregating to jobs. The labellers were mostly not told which job each activity came from, and the paper itself says this led to unclear aggregation logic and evident discrepancies, giving a sample in which the same activity (\u2018Execute sales or other financial transactions\u2019) sits behind an in-person cash-handling task for Gambling Cage Workers and behind an email-confirmation task for Online Merchants \u2014 work the caption says would be done in person with physicality in one case and solely with a computer in the other. One job-blind activity label copied to both tasks cannot represent both. The paper never reports what share of human task labels came from directly labelling the task in context versus copying aggregated activity labels, nor how several activity labels for one task were combined, so the size of the resulting error in the primary human exposure averages cannot be assessed from the paper. The authors do flag the imprecision, which is why this is major rather than critical, but the flagged problem sits inside the dataset presented as primary.",
    "anchors": [
        anchor("When we have labels for DWAs, we first aggregate them to the task level before aggregating to the occupation level.", "Methods and Data Collection - Exposure, aggregation sentence", "text"),
        anchor("We obtained human annotations by applying the rubric to each O*NET Detailed Worker Activity (DWA) and a subset of all O*NET tasks", "Methods and Data Collection - Exposure, Human Ratings bullet", "text"),
        anchor("In this analysis, we present results from human annotators as our primary results.", "Limitations of our methodology - Measuring LLMs with GPT-4", "text"),
        anchor("Human annotators were mostly unaware of the specific occupations mapped to each DWA during the labeling process.", "Limitations of our methodology - Additional Weaknesses, lack of expertise bullet", "text"),
        anchor("This led to unclear logic for aggregating tasks and occupations, as well as some evident discrepancies in labels, demonstrated in Table \\ref{tab:onet}.", "Limitations of our methodology - Additional Weaknesses, lack of expertise bullet", "text"),
        anchor("We see that aggregating over activities alone is imprecise, as evidenced by the fact that we'd expect Gambling Cage Workers to complete the given DWA in person, using some physicality while we'd expect Online Merchants to complete the same activity solely with a computer.", "First table caption (sample of occupations, tasks and activities)", "table"),
        anchor("4668.0 | Gambling Cage Workers | Execute sales or other financial transactions. | Cash checks and process credit card advances for patrons. |", "First table, Gambling Cage Workers row", "table"),
        anchor("15709 | Online Merchants | Execute sales or other financial transactions. | Deliver e-mail confirmation of completed transactions and shipment.", "First table, Online Merchants row", "table"),
    ],
    "math_or_logic_trace": "Logic, using the paper's own sample. (1) The shared activity \u2018Execute sales or other financial transactions.\u2019 appears for Gambling Cage Workers with task \u2018Cash checks and process credit card advances for patrons.\u2019 and for Online Merchants with task \u2018Deliver e-mail confirmation of completed transactions and shipment.\u2019 (2) Activity labellers were mostly unaware of the occupation, so a DWA-level labelling yields one label for that shared activity. (3) Pure DWA-to-task aggregation therefore assigns that single label to both tasks. (4) The caption expects different exposure for the two settings (in-person work with physicality, versus completing the activity solely with a computer), and the rubric's exposure conditions are about the worker completing the task, so one copied label cannot match both expectations; at least one of the pair is mislabelled under a DWA-copy route. (5) Two of the six sample rows have no DWA at all (\u2018--\u2019) and identical task text in two different occupations, showing the direct-task route is sometimes unavoidable. (6) The paper reports no count or share for direct-task versus DWA-derived human labels, no rule for combining several DWA labels on one task, and no sensitivity check excluding DWA-derived tasks, yet presents human ratings as primary. The sample proves the failure mode exists; the missing shares mean its magnitude in the full human dataset (and hence in the human averages behind the 15% direct and 47% full task shares) is unquantifiable from the paper. That weakens the primary human evidence without proving the headline values wrong, hence major.",
    "verification_script": script2,
    "verification_stdout": out2,
    "related_flag_ids": [],
}

ticket3 = {
    "violation_type": "table_arithmetic_error",
    "severity": "low",
    "title": "Results and Discussion text misstate the summary-table exposure averages",
    "headline": "The summary text overstates the human full-exposure average and misnames the direct-exposure average",
    "impact_tier": "minor",
    "claim_ids": ["C1", "C2"],
    "direction": "weakens",
    "summary": "In the Summary Statistics text, the paper says the average occupation-level direct-exposure values fall between 0.14 and 0.15 and that the figure rises to over 30% for the middle measure and surpasses 50% for the full measure. The summary table's occupation-level rows are 0.14 and 0.14 for direct (no 0.15; that value is the human task-level direct mean), 0.30 and 0.34 for middle (the human value is exactly 0.30, not over 30%), and 0.46 and 0.55 for full (the human value is 0.46, which does not surpass 50%; only the computer's 0.55 does). Later, the Discussion calls 0.14 \u2018the mean\u2019 of the full measure when 0.14 is a direct-measure mean and both full-measure means are far higher. The abstract's task-level range (about 15% direct rising to 47-56% full) does match the table's task-level rows, and the Discussion's \u2018more than twice\u2019 comparison is arithmetically right once the misnamed measure is corrected, so these are localized misstatements rather than errors that change the headline claims.",
    "anchors": [
        anchor("Both human and GPT-4 annotations indicate that average occupation-level $\\alpha$ values fall between 0.14 and 0.15, suggesting that, on average, approximately 15% of tasks within an occupation are directly exposed to LLMs.", "Results - Summary Statistics, first paragraph", "text"),
        anchor("This figure increases to over 30% for $\\beta$ and surpasses 50% for $\\zeta$.", "Results - Summary Statistics, first paragraph", "text"),
        anchor("| $\\pmb{\\alpha}$ | 0.14 | 0.14 | 0.14 | 0.16 |", "Summary-statistics table, occupation-level direct-measure row (Human mean/std, GPT-4 mean/std)", "table"),
        anchor("| $\\pmb{\\beta}$ | 0.30 | 0.21 | 0.34 | 0.22 |", "Summary-statistics table, occupation-level middle-measure row", "table"),
        anchor("| $\\pmb{\\zeta}$ | 0.46 | 0.30 | 0.55 | 0.34 |", "Summary-statistics table, occupation-level full-measure row", "table"),
        anchor("| $\\pmb{\\alpha}$ | 0.15 | 0.36 | 0.14 | 0.35 |", "Summary-statistics table, task-level direct-measure row", "table"),
        anchor("| $\\pmb{\\zeta}$ | 0.47 | 0.50 | 0.56 | 0.50 |", "Summary-statistics table, task-level full-measure row", "table"),
        anchor("The difference in means across all tasks between $\\alpha$ and $\\zeta$ of 0.42 using the GPT-4 annotations and 0.32 using the human annotations (see Figure \\ref{tab:summarystats}), suggests that the average impact of LLM-powered software on task-exposure may be more than twice as large as the mean exposure from LLMs on their own (mean $\\zeta$ of 0.14 based on both human annotations and GPT-4 annotations).", "Discussion - GPTs as a General-Purpose Technology, second paragraph", "text"),
    ],
    "math_or_logic_trace": "Occupation-level table values are direct (Human 0.14, GPT-4 0.14), middle (0.30, 0.34), full (0.46, 0.55). (1) \u2018Between 0.14 and 0.15\u2019 for occupation-level direct requires a value reaching 0.15, but both printed values round to 0.14 (each underlying value below 0.145 at two decimals); 0.15 is the human task-level direct mean, a different row of the same table. (2) \u2018Over 30%\u2019 fails for the printed human middle mean of exactly 0.30. (3) \u2018Surpasses 50%\u2019 fails for the human full mean under either level: occupation 0.46 and task 0.47 are both below 0.50; only the GPT-4 occupation full mean (0.55) surpasses it. (4) Discussion: task-level full-minus-direct is 0.56-0.14 = 0.42 (GPT-4) and 0.47-0.15 = 0.32 (Human), matching the sentence, and the ratios to the direct means are 3.0 and 2.13, so \u2018more than twice\u2019 is correct; but the parenthetical names 0.14 as the full-measure mean, whereas every printed full-measure mean is 0.46, 0.47, 0.55 or 0.56 and 0.14 is a direct-measure mean. Because the abstract's task-level claims (15% direct; 47-56% full) match the task-level rows, correcting these sentences does not change the headline ranges, hence minor.",
    "verification_script": script3,
    "verification_stdout": out3,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "checks_performed": [
        "Triaged the single deterministic forensics flag (agreement percentages in the comparison table summing to 704.90%): dismissed as a false positive, because the nine rows are three separate labeller-pair comparisons crossed with three measures, not shares of a whole; the genuine problem with that table is the collapsed-versus-exact agreement definition, ticketed separately.",
        "Recomputed the identity middle = (direct + full)/2 for every row of the summary-statistics table from the E1/E2 definitions: Human occupation 0.30 vs predicted 0.300, Human task 0.31 vs 0.310, GPT-4 task 0.35 vs 0.350, and GPT-4 occupation 0.34 vs predicted 0.345; the last gap is within two-decimal rounding of the inputs, so no arithmetic ticket was opened on the table itself.",
        "Recomputed task-level standard deviations implied by the printed task means under the label distributions (direct and full are binary; middle is 0/0.5/1 with shares recovered from direct and full): predicted Human/GPT-4 direct 0.357/0.347 (printed 0.36/0.35), middle 0.366/0.350 (printed 0.37/0.35), full 0.499/0.496 (printed 0.50/0.50); all match within rounding.",
        "Verified the comparison table's direct and full correlations against the binary correlations implied by its own agreement rates and the summary table's task-level means: implied 0.226 vs printed 0.223 and 0.655 vs printed 0.654, so the printed numbers are internally coherent at task level; the ticketed flaw is their definition and interpretation, not their arithmetic.",
        "Solved the Rubric 2 comparison rows (agreement plus correlation) for the implied Rubric 2 task-level prevalences: direct about 12% and full about 42% satisfy both the Rubric-2-versus-Human and Rubric-1-versus-Rubric-2 rows simultaneously (the alternative full-measure root near 74% does not), so no separate inconsistency was found there.",
        "Checked the occupation-ranking table: within each labeller group the printed percentages descend in order, each is consistent with an equal-weight task fraction (for example 95.2% = 20/21, 92.9% = 13/14, 76.5% = 13/17), and the human-versus-model \u2018fully exposed\u2019 counts (15 versus 86 occupations at 100% on the full measure) differ sharply, reinforcing the agreement ticket without constituting a separate arithmetic error; the \u2018highest variance\u2019 row's units are not stated clearly enough to verify, so it was not ticketed.",
        "Counted the no-exposure occupation list: 34 rows, matching its caption of 34 occupations.",
        "Traced the headline task shares to their source rows: about 15% direct matches the task-level direct means (Human 0.15, GPT-4 0.14) and 47-56% full matches the task-level full means (0.47, 0.56), so the abstract's range is correctly sourced at task level (the occupation-level misstatements in the text are ticketed separately).",
        "Attempted to trace the worker-level headlines (80% of workers at or above 10% on the middle measure; 19% at or above half) to a supporting distribution: no such distribution table appears in the assigned tables, the threshold figure uses equal task weights and occupation shares (21.6% of occupations at or above half on the human middle measure), and aggregating the Job Zone text shares (0.00%, 6.11%, 10.57%, 34.5%, 26.45%) by the table's worker totals gives 16.6% above half; because the labeller, the at-or-above versus above boundary, and the core-versus-equal weighting are confounded across these sources and the job-level data are not in the workspace, the 19% figure was not ticketed as a proven arithmetic error.",
        "Compared core-task weighting across assigned displays: the summary table and the correlation figure weight core tasks double, the ranking table and the threshold figure weight tasks equally, and each caption states its choice; the 80%/19% sentence itself states neither labeller nor weighting, which is recorded here as an untraceable attribution rather than a proven numerical error.",
        "Checked label ordering everywhere in the assigned tables (direct <= middle <= full for every summary-table row and for the ranking table's repeated occupations such as Mathematicians), and the Discussion's software increments (0.42 GPT-4, 0.32 Human) and \u2018more than twice\u2019 ratio against the direct means (3.0 and 2.13); both hold once the misnamed measure in that sentence is corrected (ticketed as minor).",
        "Read the full rubric appendix against the summary rubric box: image-capability labels are folded into the software category as the footnote states, and although the appendix's image-category wording (\u2018significant reduction\u2019) is looser than the stated at-least-half threshold, the main definition applies the half threshold to LLM-powered systems generally, so no separate threshold ticket was opened on that wording alone.",
        "Confirmed no replication files are present in the workspace, so the annotation-to-occupation pipeline (including the unreported share of direct-task versus activity-derived human labels in the second ticket) could only be audited internally, not recomputed from raw labels.",
    ],
}

out_path = root / "analysis/pkt_294c69b9d0f5_submission.json"
out_path.write_text(json.dumps(submission, indent=2) + "\n")
print(f"wrote {out_path} tickets={len(submission['new_tickets'])}")
