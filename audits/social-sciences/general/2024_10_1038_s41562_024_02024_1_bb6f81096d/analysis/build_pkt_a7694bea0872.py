import json, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
paper = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
M = "\u2212"  # minus sign used in paper

def anchor(quote, location, kind="text"):
    assert quote in paper, f"ANCHOR NOT FOUND: {quote!r}"
    return {
        "exact_quote": quote,
        "location": location,
        "source_kind": kind,
        "file_path": "parsed/paper.md",
    }

def script_and_stdout(name):
    p = ROOT / "analysis" / name
    text = p.read_text(encoding="utf-8")
    # standalone: no local file reads
    assert "open(" not in text and "read_text" not in text and "parsed/" not in text
    out = subprocess.run(["python3", str(p)], capture_output=True, text=True, check=True, cwd=str(ROOT))
    return text, out.stdout

s1, o1 = script_and_stdout("check_c4_identity.py")
s2, o2 = script_and_stdout("check_creation_ci.py")
s3, o3 = script_and_stdout("check_multiplicity.py")
s4, o4 = script_and_stdout("check_division_labor.py")

tickets = [
    {
        "violation_type": "identification_flaw",
        "severity": "high",
        "title": "Relative human-versus-AI performance is built into the strong-synergy score it is used to explain",
        "headline": "The subgroup used to explain strong synergy also decides which baseline is subtracted, so part of the finding is true by definition.",
        "impact_tier": "major",
        "claim_ids": ["C4"],
        "direction": "weakens",
        "summary": (
            "Strong synergy compares the combined human-AI system with whichever of human alone or AI alone did better. "
            "Splitting studies by who did better therefore also splits them by which baseline was subtracted. "
            "When AI alone did better, the strong-synergy score equals the weak-synergy score minus the AI advantage; "
            "when the human alone did better, strong and weak synergy are the same comparison. Using the reported AI-better values, "
            "the implied AI advantage is about 1.28, larger than the whole 1.00 gap between the human-better and AI-better strong-synergy averages. "
            "The test therefore partly restates the definition instead of showing an independent explanatory effect, and it cannot by itself support the "
            "suggestion that better humans are better at deciding when to trust the AI. Table S2 also does not mark this moderator as pre-registered, unlike task type."
        ),
        "anchors": [
            anchor("human alone or AI alone, whichever one performs better, on average.", "Methods, section 4.2.1 Calculation of Effect Size"),
            anchor("Who performed better alone on the task (Human, AI)", "Supplementary Table S2, moderator definitions", "table"),
            anchor("Table S2: Descriptions of the moderator variables. *Indicates a pre-registered moderator variable.", "Supplementary Table S2 caption", "table"),
            anchor("| *Task Type | Type of task evaluated |", "Supplementary Table S2, Task Type row", "table"),
            anchor("size for strong synergy of g = 0.46 (95%CI 0.28 to 0.66, a medium-sized effect [21]). But when", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor(f"relative to the AI alone, with a negative effect size for strong synergy of g = {M}0.54 (95%CI {M}0.71 to", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("effect size for this type of weak synergy was positive and medium to large in magnitude (g = 0.74,", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
        ],
        "math_or_logic_trace": (
            "Definitions from Methods 4.2.1: strong synergy uses baseline = max(human alone, AI alone); weak synergy (better than human alone) uses baseline = human alone. "
            "Per effect size, in raw mean-difference units: if human is max, strong = combined - human = weak; if AI is max, strong = combined - AI = weak - (AI - human). "
            "The moderator 'Who Performed Better?' (Table S2: Human, AI) is exactly the indicator of which case applies, and it is computed from the same human-alone and AI-alone means that enter the outcome. "
            "Reported pooled values (Results 2.2): AI-better weak g = 0.74, AI-better strong g = -0.54, human-better strong g = 0.46. "
            "Implied AI-minus-human gap in the AI-better subgroup = 0.74 - (-0.54) = 1.28 (approximate in pooled g units if pooled SDs differ across comparisons; exact in raw units per effect size). "
            "Strong subgroup difference = 0.46 - (-0.54) = 1.00. The definitional gap term (1.28) exceeds the entire strong subgroup difference (1.00), so the reported strong-synergy moderation (p < 0.0001) is mechanically inflated by construction and is not a test of an exogenous moderator. "
            "Table S2 marks pre-registered moderators with '*': Task Type carries '*', Who Performed Better? does not, so this derived moderator was not flagged as pre-registered."
        ),
        "verification_script": s1,
        "verification_stdout": o1,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "medium",
        "title": "Creation-task gains are presented as significant even though their interval includes no effect",
        "headline": "Creation tasks look better than decision tasks, but the creation average itself is not significantly above zero.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The abstract reports performance losses for decision tasks and 'significantly greater gains' for creation tasks, and the Discussion describes creation tasks as associated with performance gains. "
            "In the Results, however, the creation-task average for strong synergy is g = 0.19 with a 95% confidence interval from -0.09 to 0.48, which includes no effect, and the authors state it was not significantly different from 0, based on only 34 effect sizes. "
            "The significant p value of 0.0061 tests only the difference between creation and decision tasks; it does not show that creation tasks themselves beat the best of human alone or AI alone. "
            "Summary sections therefore overstate the creation-task finding by omitting the Results-section caveat."
        ),
        "anchors": [
            anchor("Second, we found performance losses in tasks that involved making decisions and significantly", "Abstract"),
            anchor("greater gains in tasks that involved creating content.", "Abstract"),
            anchor(f"pooled effect size for strong synergy was significantly negative (g = {M}0.27, 95%CI {M}0.44 to {M}0.10),", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor(f"size for strong synergy was positive (g = 0.19, 95%CI {M}0.09 to 0.48), pointing to strong synergy", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("significantly different from 0 (presumably because of the relatively small sample size of n = 34), the", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("tasks associated with performance losses and creation tasks associated with performance gains.", "Discussion, Moderating Effect of Task Type"),
        ],
        "math_or_logic_trace": (
            "Creation-task strong synergy reported in Results 2.2: g = 0.19, 95% CI -0.09 to 0.48. The interval includes 0, so creation versus zero is not significant at the 5% level; the text confirms this ('not significantly different from 0', n = 34, about 9% of 370 effect sizes). "
            "Back-calculation from the CI (normal approximation): SE approx (0.48 - (-0.09)) / (2 x 1.96) = 0.145, z = 0.19 / 0.145 = 1.31, p approx 0.19. "
            "By contrast the creation-minus-decision difference is 0.19 - (-0.27) = 0.46 with normal-approx p approx 0.0066, matching the reported moderation p = 0.0061. "
            "Hence the only significant creation-related contrast is versus decision tasks, not versus the no-synergy value of zero, contrary to the impression created by the abstract and Discussion wording."
        ),
        "verification_script": s2,
        "verification_stdout": o2,
        "related_flag_ids": [],
    },
    {
        "violation_type": "multiple_comparisons",
        "severity": "medium",
        "title": "Many moderator tests were run without a stated correction, leaving marginal findings fragile",
        "headline": "Dozens of moderator tests were run at the usual 5% threshold with no stated adjustment, so borderline results may be chance findings.",
        "impact_tier": "major",
        "claim_ids": ["C3"],
        "direction": "weakens",
        "summary": (
            "The authors ran a separate moderator analysis for each study feature, separately for strong and weak synergy. Table S2 lists 11 moderators, giving 22 moderator-by-outcome tests before any subgroup contrasts, with no correction for multiple testing stated. "
            "At a Bonferroni-adjusted 5% level (per-test alpha about 0.0023), the task-type result (p = 0.0061, adjusted p about 0.13), the AI-type result (p = 0.0264, adjusted p about 0.58) and the experimental-design result (p = 0.0290, adjusted p about 0.64) would not be significant. "
            "Very strong results such as relative performance and data type (p < 0.0001) would survive. The marginal moderator findings should therefore be treated as exploratory rather than established."
        ),
        "anchors": [
            anchor("in the model. To perform our moderator analyses, we conducted separate meta-regressions for each", "Methods, section 4.2.2 Meta-Analytic Model"),
            anchor("publication date (2) pre-registration status (3) experimental design (4) data type (5) task type", "Methods, section 4.1.3 Data Collection and Coding"),
            anchor("(6) task output (7) AI type (8) AI explanation (9) AI confidence (10) participant type and (11)", "Methods, section 4.1.3 Data Collection and Coding"),
            anchor("First, we found that the type of task significantly moderated strong human-AI synergy (p = 0.0061).", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("human-AI systems (p = 0.0264), and the experimental design moderated weak synergy in human-AI", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("systems (p = 0.0290).", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
        ],
        "math_or_logic_trace": (
            "Table S2 lists 11 moderators: Publication Date, Experimental Design, Data Type, Task Type, AI Type, AI Explanation, Participant Type, Division of Labor, Task Output, AI Confidence, Who Performed Better?. "
            "Methods 4.2.2 states separate meta-regressions were run for each moderator variable, and Results 2.2 reports tests for both strong and weak synergy, i.e. at least 11 x 2 = 22 omnibus moderator tests (subgroup-level tests add more). No Bonferroni, Holm or false-discovery adjustment is stated anywhere in the paper. "
            "Bonferroni per-test alpha = 0.05 / 22 = 0.00227. Adjusted p = min(1, p x 22): task type 0.0061 -> 0.134; AI type 0.0264 -> 0.581; experimental design 0.0290 -> 0.638; the p < 0.0001 bound -> < 0.0022, which survives. "
            "Thus the marginal findings highlighted as significant depend on uncorrected per-test thresholds across a large family of tests."
        ),
        "verification_script": s3,
        "verification_stdout": o3,
        "related_flag_ids": [],
    },
    {
        "violation_type": "non_significant_spin",
        "severity": "low",
        "title": "Division of labor is called a significant moderator even though its own test was not significant",
        "headline": "The Discussion recommends focusing on division of labor as a proven factor, but the paper's own test of it was not significant and rested on four effect sizes.",
        "impact_tier": "minor",
        "claim_ids": [],
        "direction": "weakens",
        "summary": (
            "In the Results, division of labor is listed among the moderators that were not statistically significant, and the supplement states the difference with and without a pre-set division of labor was not statistically significant, based on only 4 effect sizes from 3 experiments (subgroup average labelled N.S.). "
            "The Discussion nevertheless tells researchers to shift focus to 'the significant and less researched moderators we identified', listing division of labor among them. "
            "That mislabels a non-significant, very small subgroup as an established significant moderator. The pooled results are unaffected, so this is a localized inconsistency in the recommendations."
        ),
        "anchors": [
            anchor("The remaining moderators we investigated were not statistically significant for strong or weak", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("human-AI synergy (explanation, confidence, participant type, division of labor).", "Results, section 2.2 Heterogeneity of Human-AI Synergy"),
            anchor("of labor was not statistically significant. However, with the 4 effect sizes from these 3 experiments,", "Supplementary Section S3.3 Division of Labor", "appendix"),
            anchor("we did find that positive human-AI synergy (g = 0.22, N.S.) occurred among experiments with a", "Supplementary Section S3.3 Division of Labor", "appendix"),
            anchor("instead shift focus to the significant and less researched moderators we identified: the baseline", "Discussion, Surprisingly Insignificant Moderators"),
            anchor("performance of the human and AI alone, the type of task they perform, and the division of labor", "Discussion, Surprisingly Insignificant Moderators"),
        ],
        "math_or_logic_trace": (
            "Results 2.2 lists division of labor among moderators 'not statistically significant for strong or weak' synergy. Supplementary S3.3 repeats that the with-versus-without division-of-labor difference 'was not statistically significant', based on 4 effect sizes from 3 experiments, with subgroup g = 0.22 explicitly labelled N.S. "
            "Those 4 effect sizes are 4/370 = 1.1% of the sample and 3/106 = 2.8% of experiments. "
            "Discussion nevertheless groups 'the division of labor between them' under 'the significant and less researched moderators we identified', directly contradicting the reported non-significant test. A significant result in the no-division subgroup alongside a non-significant result in the tiny division subgroup does not itself establish a significant difference between subgroups."
        ),
        "verification_script": s4,
        "verification_stdout": o4,
        "related_flag_ids": [],
    },
]

submission = {
    "new_tickets": tickets,
    "checks_performed": [
        "Read Results sections 2.1-2.2, the Discussion moderator sections, Methods sections 4.1.3 and 4.2.1-4.2.2, Table S2 moderator definitions (including pre-registration asterisks), Table S4 heterogeneity, and supplementary sections S3.1 and S3.3 on descriptive statistics and division of labor.",
        "Back-calculated standard errors, z values and approximate p values from every reported subgroup confidence interval in scope (creation, decision, human-better strong, AI-better strong and AI-better weak); checked interval midpoints, whether intervals include zero, and that the creation-minus-decision difference (normal-approx p about 0.0066) matches the reported moderation p = 0.0061.",
        "Checked the relative-performance moderator against the paper's own definitions of strong synergy (baseline is whichever of human alone or AI alone performed better) and weak synergy (baseline is human alone); derived the per-effect identity strong = weak when the human is max and strong = weak - (AI - human) when AI is max, and quantified the implied definitional gap (1.28) against the reported strong subgroup difference (1.00).",
        "Counted the 11 moderators listed in Table S2 across the two synergy outcomes (22 tests, matching the stated separate meta-regression per moderator), searched the paper for any stated multiple-testing correction (none found), and applied a Bonferroni adjustment to the reported moderation p values (0.0061, 0.0264, 0.0290 and the p < 0.0001 bound).",
        "Compared every moderator described as significant in the Discussion and abstract against the Results-section list of non-significant moderators and the supplementary division-of-labor analysis (4 effect sizes, 3 experiments, g = 0.22 labelled N.S., difference not statistically significant).",
        "Triaged the deterministic sample-drift flag: the 4,886 figure is the forward-citation search count in the PRISMA flow (Figure S1), while 34 is the creation-task subgroup size in the results; these are incomparable quantities, so the flag is a false positive and no ticket was opened for it.",
        "Verified Table S4 heterogeneity additions as context (strong: 23.9% + 73.8% = 97.7%; weak: 43.6% + 50.2% = 93.8%) and confirmed no local replication files were available in the workspace, so all quantitative checks were reproduced from the paper's reported numbers with standalone scripts.",
    ],
}

out_path = ROOT / "analysis/pkt_a7694bea0872_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out_path} with {len(tickets)} tickets")
for t in tickets:
    print(t["title"][:80], "| anchors:", len(t["anchors"]))
