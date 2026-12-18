import json, subprocess, sys, textwrap
from pathlib import Path

ROOT = Path("/tmp/apr-swarm-work/paper_1b1705db6bd8/data/papers/10_1038_s41746_023_00979_5_8168e6095a")
OUT = ROOT / "analysis" / "pkt_b71949bad125_submission.json"
PY = "/home/epsilon/Desktop/auto-peer-review/.venv/bin/python"

script1 = r'''
# Standalone verification for subgroup_moderator ticket 1 (no local file reads).
# All numbers are hardcoded from the paper:
# - Distress subgroup tests (Results of Meta-analysis): generative F(2,19)=4.883 p=0.019;
#   multimodal F(2,19)=3.655 p=0.045; platform F(3,18)=3.261 p=0.046; age F(2,19)=3.691 p=0.044;
#   health status F(2,19)=7.152 p=0.005; gender (continuous) F(1,19)=0.105 p=0.749.
# - Well-being subgroup tests: age F(2,12)=1.444 p=0.274; health F(2,12)=1.624 p=0.238;
#   generation F(2,12)=1.253 p=0.32; interaction F(2,12)=1.338 p=0.299;
#   platform F(3,11)=1.677 p=0.23; gender F(1,12)=0.462 p=0.51.
# - Distress heterogeneity Q df=20 (21 effect sizes); well-being Q df=13 (14 effect sizes).
# - Fig. 3 distress effect sizes (g [95% CI]) with multimodal/voice flag from Table 1:
#   multimodal trials in distress are Liu, He, Ogawa only; all other distress trials are text-based.
# A test that two subgroup means differ has numerator df = (number of subgroups - 1):
# 1 for a two-subgroup moderator, 2 for the three platforms present in each outcome.
from scipy.stats import f as f_dist, norm
import math

tests = [
    ("distress generative", 4.883, 2, 19, 0.019, 1),
    ("distress multimodal", 3.655, 2, 19, 0.045, 1),
    ("distress age", 3.691, 2, 19, 0.044, 1),
    ("distress health", 7.152, 2, 19, 0.005, 1),
    ("distress platform", 3.261, 3, 18, 0.046, 2),
    ("distress gender(cont.)", 0.105, 1, 19, 0.749, 1),
    ("wellbeing age", 1.444, 2, 12, 0.274, 1),
    ("wellbeing health", 1.624, 2, 12, 0.238, 1),
    ("wellbeing generation", 1.253, 2, 12, 0.32, 1),
    ("wellbeing interaction", 1.338, 2, 12, 0.299, 1),
    ("wellbeing platform", 1.677, 3, 11, 0.23, 2),
    ("wellbeing gender(cont.)", 0.462, 1, 12, 0.51, 1),
]
print("name | F | reported df | p from reported df | reported p | p if F were a (groups-1)-df difference test")
for name, F, df1, df2, p_rep, df1_correct in tests:
    p_rep_df = f_dist.sf(F, df1, df2)
    p_correct = f_dist.sf(F, df1_correct, df2)
    print(f"{name}: F={F} df=({df1},{df2}) p_calc={p_rep_df:.4f} reported={p_rep} correct_df1={df1_correct} p_at_correct_df={p_correct:.4f}")

print()
print("Denominator check: distress 21 effect sizes (Q df=20): binary df2=19=21-2 coefficients, platform df2=18=21-3.")
print("Well-being 14 effect sizes (Q df=13): binary df2=12=14-2, platform df2=11=14-3. Numerator df equals the number of subgroup coefficients, i.e. a joint test that all subgroup means are zero, not that they are equal.")
print()
# Multimodal bound: fixed-effect SE is a lower bound for any random-effects subgroup SE.
es = [
    ("Sabour", 0.10, -0.18, 0.37, False), ("Sabour", 0.23, -0.05, 0.51, False),
    ("Tawfik", 2.37, 1.94, 2.80, False),
    ("Nicol", 0.69, -0.30, 1.69, False), ("Nicol", 0.91, -0.10, 1.93, False),
    ("Liu", 0.94, 0.42, 1.46, True), ("Liu", 0.34, -0.15, 0.84, True),
    ("Bennion", 0.04, -0.36, 0.45, False), ("He", 0.88, 0.50, 1.27, True),
    ("Romanovsky", 3.98, 3.24, 4.73, False), ("Romanovsky", 1.70, 1.20, 2.21, False),
    ("Fitzpatrick", 0.62, 0.08, 1.16, False), ("Fitzpatrick", -0.15, -0.68, 0.38, False),
    ("Terblanche", 0.11, -0.16, 0.38, False), ("Ogawa", 1.02, 0.09, 1.95, True),
    ("Klos", 0.48, -0.08, 1.05, False),
    ("Bird", -0.15, -0.46, 0.16, False), ("Bird", -0.16, -0.47, 0.15, False), ("Bird", -0.20, -0.51, 0.12, False),
    ("Prochaska", 0.11, -0.21, 0.42, False), ("Prochaska", 0.13, -0.19, 0.44, False),
]
def fe_se(rows):
    w = [1.0 / ((hi - lo) / (2 * 1.96)) ** 2 for _, _, lo, hi, _ in rows]
    return math.sqrt(1.0 / sum(w))
se_multi = fe_se([r for r in es if r[4]])
se_text = fe_se([r for r in es if not r[4]])
se_diff_lb = math.sqrt(se_multi ** 2 + se_text ** 2)
diff_reported = abs(0.828 - 0.665)
z_max = diff_reported / se_diff_lb
p_min = 2 * norm.sf(z_max)
print(f"Multimodal vs text: SE_text>={se_text:.3f} SE_multi>={se_multi:.3f} SE_diff>={se_diff_lb:.3f} (fixed-effect lower bounds)")
print(f"Reported difference = {diff_reported:.3f}; maximum possible |z| = {z_max:.2f}; minimum possible two-sided normal p = {p_min:.3f}, versus reported p=0.045.")
'''.lstrip()

script2 = r'''
# Standalone verification for multiple-comparisons ticket (no local file reads).
# All 14 moderator p-values hardcoded from Results of Meta-analysis (7 per outcome).
distress = [("generation",0.019),("interaction",0.045),("platform",0.046),("age",0.044),("health",0.005),("gender",0.749),("control",0.06)]
wellbeing = [("age",0.274),("gender",0.51),("health",0.238),("generation",0.32),("interaction",0.299),("platform",0.23),("control",0.948)]

def holm(pairs):
    m = len(pairs)
    ordered = sorted(pairs, key=lambda x: x[1])
    out = []
    running = 0.0
    for i, (name, p) in enumerate(ordered):
        running = max(running, min(1.0, (m - i) * p))
        out.append((name, p, running))
    return out

for label, pairs in [("distress family (7 tests)", distress), ("both outcomes (14 tests)", distress + wellbeing)]:
    m = len(pairs)
    print(label, f"Bonferroni/Holm first-step alpha = {0.05/m:.5f}")
    for name, p, adj_p in holm(pairs):
        print(f"  {name}: reported p={p} Holm-adjusted p={adj_p:.3f} Bonferroni-adjusted p={min(1.0, p*m):.3f} survives={adj_p < 0.05}")
    print(f"  P(at least one p<0.05 if all null) = {1 - 0.95**m:.3f}")
print("No distress moderator except health (p=0.005) survives Holm within its own 7-test family; across all 14 tests none survives (smallest Holm-adjusted p=0.070).")
'''.lstrip()

script3 = r'''
# Standalone verification for small-subgroup ticket (no local file reads).
# Distress trials are the 13 trials listed in Fig. 3. Classifications are from Table 1
# (generation approach, interaction mode, delivery platform, health status per trial).
# Table 4 counts (hardcoded) cover all 15 meta-analysis RCTs, including Drouin et al.
# (generative, multimodal, desktop app) and Papadopoulos et al. (retrieval, voice, robot),
# which appear in the well-being Fig. 4 but not in the distress Fig. 3.
trials = {
    "Sabour":      ("generative", "text", "instant messenger", "non-clinical"),
    "Tawfik":      ("retrieval", "text", "instant messenger", "clinical/subclinical"),
    "Nicol":       ("retrieval", "text", "smartphone/tablet app", "clinical/subclinical"),
    "Liu":         ("retrieval", "multimodal/voice", "instant messenger", "clinical/subclinical"),
    "Bennion":     ("retrieval", "text", "web-based", "non-clinical"),
    "He":          ("generative", "multimodal/voice", "instant messenger", "clinical/subclinical"),
    "Romanovsky":  ("generative", "text", "smartphone/tablet app", "clinical/subclinical"),
    "Fitzpatrick": ("retrieval", "text", "smartphone/tablet app", "clinical/subclinical"),
    "Terblanche":  ("retrieval", "text", "instant messenger", "non-clinical"),
    "Ogawa":       ("retrieval", "multimodal/voice", "smartphone/tablet app", "clinical/subclinical"),
    "Klos":        ("retrieval", "text", "instant messenger", "non-clinical"),
    "Bird":        ("retrieval", "text", "web-based", "non-clinical"),
    "Prochaska":   ("retrieval", "text", "smartphone/tablet app", "clinical/subclinical"),
}
table4_all15 = {"generative": 4, "retrieval": 11, "multimodal/voice": 5, "text": 10,
                "smartphone/tablet app": 6, "instant messenger": 6, "web-based": 2, "robot": 1,
                "clinical/subclinical": 8, "non-clinical": 7}
labels = ["generation", "interaction mode", "delivery platform", "health status"]
print(f"Distress trials counted from Fig. 3 list: {len(trials)} (paper text: 13 trials examined distress, of 15 RCTs)")
for j, lab in enumerate(labels):
    counts = {}
    for vals in trials.values():
        counts[vals[j]] = counts.get(vals[j], 0) + 1
    for k in sorted(counts):
        print(f"{lab} = {k}: distress trials={counts[k]} Table4_all15={table4_all15.get(k, 0)}")
print("Missing from distress: robot=0 in distress vs 1 in Table 4; generative 3 vs 4; multimodal/voice 3 vs 5.")
print("The web-based platform comparison rests on 2 distress trials (Bird, Bennion) while overall distress I2=95.3%.")
'''.lstrip()

def run(script):
    p = subprocess.run([PY, "-c", script], capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stdout); print(p.stderr); sys.exit(1)
    return p.stdout

s1_out, s2_out, s3_out = run(script1), run(script2), run(script3)
print("---SCRIPT1---"); print(s1_out)
print("---SCRIPT2---"); print(s2_out)
print("---SCRIPT3---"); print(s3_out)

def anchor(quote, location):
    return {"exact_quote": quote, "location": location, "source_kind": "text", "file_path": "parsed/paper.md"}

ticket1 = {
    "violation_type": "impossible_statistic",
    "severity": "critical",
    "title": "Distress moderator F-tests have the wrong degrees of freedom and test the wrong null hypothesis",
    "headline": "The subgroup tests do not actually compare the subgroups",
    "summary": "The paper says generative, multimodal, older and clinical subgroups beat their counterparts, citing F tests. But a two-group comparison should have 1 numerator degree of freedom, not 2, and the platform test should have 2, not 3. The degrees of freedom follow the number of subgroups exactly, which is the signature of a test asking whether these subgroup effects differ from zero at all, rather than whether the subgroups differ from each other. Recomputing the p-values from the printed F values and degrees of freedom reproduces the reported p-values exactly, confirming they belong to that wrong test. The multimodal claim also fails a basic arithmetic bound: a difference of only 0.163 cannot yield p=0.045 given how imprecise the subgroup estimates must be. As reported, none of the five claimed distress moderations is actually demonstrated.",
    "impact_tier": "critical",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("generative CAs (g=1.244) in contrast to retrieval-based ones (g=0.523, F(2, 19)=4.883, p=0.019),", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("(g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("(g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("(g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("clinical/subclinical population (g=1.069) compared to non-clinical population (g=0.107, F (2,19)", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("psychological distress (g=-0.47, F (1, 19) =0.105, p=0.749). Similarly, CA intervention effects", "Results of Meta-analysis, gender meta-regression for psychological distress"),
        anchor("(Q = 267.98, df = 20, p = 0.00, I2=95.3%)", "Results of Meta-analysis, distress heterogeneity (Fig. 3)"),
        anchor("(Q = 85.70, df = 13, p = 0.00, I2=91.3%)", "Results of Meta-analysis, well-being heterogeneity (Fig. 4)"),
        anchor("p=0.51), health status (F(2, 12)=1.624, p=0.238), the response generation approach (F(2, 12)", "Results of Meta-analysis, subgroup analyses for psychological well-being"),
        anchor("mixed-effects models for the subgroup analyses, while a meta-regression approach was employed", "Meta-analysis methods, subgroup analyses"),
    ],
    "math_or_logic_trace": "A test that subgroup means differ must have numerator df = number of subgroups minus 1: 1 for every two-subgroup moderator (generation, interaction mode, age, health status) and 2 for the three delivery platforms actually present in each outcome. Every categorical moderator is instead reported with numerator df equal to the number of subgroups: F(2,19) for all binary distress moderators, F(3,18) for distress platform, F(2,12) for binary well-being moderators and F(3,11) for well-being platform. The denominator pattern confirms one coefficient per subgroup was fitted (no overall intercept): distress has 21 effect sizes (Q df=20), so binary models have residual df 19=21-2 and platform 18=21-3; well-being has 14 effect sizes (Q df=13), giving 12=14-2 and 11=14-3. The omnibus test of all subgroup coefficients jointly equals zero ('all subgroup effects are zero') is not a test that the subgroups differ from each other. The continuous gender moderator is correctly reported with 1 numerator df, showing the 2-df binary tests are not a reporting convention. Recomputing p from F with the printed dfs reproduces every reported p to rounding (script), proving the p-values belong to the wrong (joint) test. The correct difference test cannot be recovered from a joint F, so none of the five claimed distress moderations is established by the reported tests. Independently, the multimodal claim is impossible as a difference test: the reported difference is |0.828-0.665|=0.163, but even with zero heterogeneity and treating all effect sizes as independent, the fixed-effect lower bound on the SE of the difference (from the Fig. 3 confidence intervals) is 0.137, capping |z| at 1.19 and forcing p>=0.234, not p=0.045 (script).",
    "verification_script": script1,
    "verification_stdout": s1_out,
    "related_flag_ids": ["flg_ede98cc7ad4b"],
}

ticket2 = {
    "violation_type": "multiple_comparisons",
    "severity": "high",
    "title": "Fourteen moderator tests are reported without any multiplicity adjustment",
    "headline": "Many subgroup tests were run without any allowance for repeated testing",
    "summary": "The authors tested seven possible moderators for distress and seven more for well-being, then highlighted every distress result below p=0.05 as a real pattern in the abstract and discussion. With that many tests, several small p-values are expected by chance alone, and no adjustment for repeated testing is reported anywhere in the paper. Applying standard Holm or Bonferroni adjustment to the reported p-values leaves at most the health-status result within the distress family, and nothing at all when both outcomes are counted together. The three borderline results at p=0.044 to 0.046 therefore cannot be presented as established findings.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("These effects were more pronounced in CAs that are multimodal, generative AI-based, integrated", "Abstract"),
        anchor("with mobile/instant messaging apps, and targeting clinical/subclinical and elderly populations.", "Abstract"),
        anchor("To investigate potential sources of heterogeneity, we conducted a series of subgroup", "Meta-analysis methods"),
        anchor("analyses on the two primary psychological outcomes. In accordance with previous research, we", "Meta-analysis methods"),
        anchor("(g=0.665, F (2, 19) = 3.655, p = 0.045). Additionally, the effect was stronger when the", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("(g=0.751), than that observed for web-based platforms (g=-0.075, F (3,18) =3.261, p=0.046). As", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("(g=0.846) in comparison with adolescents/young adults (g=0.64, F (2, 19) =3.691, p=0.044).", "Results of Meta-analysis, subgroup analyses for psychological distress"),
        anchor("=1.253, p=0.32), interaction mode (F(2, 12) = 1.338, p = 0.299) and delivery platform (F(3,", "Results of Meta-analysis, subgroup analyses for psychological well-being"),
    ],
    "math_or_logic_trace": "Seven moderators (gender, age, health status, generation approach, interaction mode, platform, control type) were each tested for two outcomes = 14 tests, with no adjustment mentioned in the Methods (script lists all 14 reported p-values). Taking the reported p-values at face value: within the 7-test distress family the Holm-adjusted p-values are health 0.005->0.035 (survives), generative 0.019->0.114, age 0.044->0.220, interaction 0.045->0.220, platform 0.046->0.220; across all 14 tests the smallest Holm-adjusted p is 0.070, so nothing survives. Under a global null, the chance of at least one p<0.05 among 14 tests is 51%. The three borderline distress results (p=0.044, 0.045, 0.046) are exactly the cluster flagged by the deterministic p-density check (3 of 5 p-values in [0.001,0.050] fall in [0.040,0.050]). The Abstract and Discussion nevertheless present five distress moderators as established 'more pronounced' effects with no exploratory or multiplicity caveat.",
    "verification_script": script2,
    "verification_stdout": s2_out,
    "related_flag_ids": ["flg_ede98cc7ad4b"],
}

ticket3 = {
    "violation_type": "other",
    "severity": "medium",
    "title": "Headline distress subgroup comparisons rest on two or three trials, fewer than the Table 4 counts suggest",
    "headline": "Several headline subgroup comparisons rest on only two or three distress trials",
    "summary": "Table 4 counts subgroups across all 15 trials, but the distress results come from only 13 trials. Recounting those 13 trials shows the generative and multimodal/voice comparisons each rest on just 3 trials, the web-based platform comparison on 2 trials, and there is no robot trial in the distress analysis at all. Against a background of 95% heterogeneity, means based on two or three trials swing easily, yet the abstract presents these subgroup patterns as firm conclusions. The paper only acknowledges the small generative sample when discussing individual AI models, not for its headline subgroup claims.",
    "impact_tier": "major",
    "claim_ids": ["C4"],
    "direction": "weakens",
    "anchors": [
        anchor("A total of 15 studies, involving 1744 participants, were eligible for inclusion in our meta-analysis. Among these, 13 trials examined indicators of psychological distress (Fig. 3), and eight", "Results of Meta-analysis"),
        anchor("Generative (n=4)", "Table 4, response generation approach subgroups"),
        anchor("Multimodal/voicebased (n=5)", "Table 4, interaction mode subgroups"),
        anchor("platform (n=2)", "Table 4, delivery platform subgroups"),
        anchor("Robot (n=1)", "Table 4, delivery platform subgroups"),
        anchor("p<0.001, I2=95.3%) and psychological well-being (Q=85.7, p<0.001, I2=91.3%). Egger’s", "Results of Meta-analysis, heterogeneity"),
        anchor("were unable to examine the effect of specific AI models on outcomes due to the limited sample", "Discussion, limitations"),
    ],
    "math_or_logic_trace": "Table 4 subgroup counts cover all 15 meta-analysis RCTs, but the distress analyses cover only the 13 trials in Fig. 3 (script recounts them with their Table 1 classifications). The two RCTs absent from distress are the generative/multimodal desktop trial and the voice/robot trial in the well-being figure, so in the distress analyses generative rests on 3 trials (not 4), multimodal/voice on 3 trials (not 5), the web-based platform on 2 trials (Bird, Bennion; not a robust subgroup), and robot on 0 trials. With overall distress heterogeneity I2=95.3%, subgroup means estimated from 2-3 trials are highly unstable, yet the Abstract and Discussion state the pronounced-effect conclusions ('more pronounced in multimodal, generative... targeting clinical/subclinical and elderly populations') without conveying how few distress trials sit behind the generative, multimodal and web-based comparisons. The Discussion acknowledges the limited generative sample only for model-specific effects, not for the headline subgroup claims.",
    "verification_script": script3,
    "verification_stdout": s3_out,
    "related_flag_ids": [],
}

submission = {
    "new_tickets": [ticket1, ticket2, ticket3],
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed every distress and well-being moderator p-value from its reported F and degrees of freedom with scipy.stats.f, and compared against the correct (subgroups-1) numerator df (standalone script in ticket 1).",
        "Checked denominator-df arithmetic against the numbers of effect sizes implied by the heterogeneity Q degrees of freedom (distress Q df=20, well-being Q df=13) to identify how many subgroup coefficients were fitted.",
        "Reconstructed the 21 Fig. 3 distress effect sizes and their Table 1 classifications; computed fixed-effect subgroup standard errors as lower bounds on any random-effects standard error and tested whether the reported multimodal-versus-text difference (0.828 vs 0.665, p=0.045) is attainable (standalone script in ticket 1).",
        "Exploratory study-level DerSimonian-Laird reconstruction of subgroup means (not submitted as definitive, because the exact three-level REML fit cannot be reproduced without data/code): it closely reproduced the reported subgroup g values but gave no significant generative, multimodal or age difference, consistent with the wrong-null diagnosis.",
        "Listed all 14 moderator p-values (7 moderators x 2 outcomes) and computed Bonferroni and Holm adjusted p-values and the global-null probability of at least one p<0.05 (standalone script in ticket 2).",
        "Triaged the deterministic p-density flag flg_ede98cc7ad4b: the 3 of 5 p-values in [0.040,0.050] are the age (0.044), interaction (0.045) and platform (0.046) distress tests; binomial caliper p=0.0611 is not itself decisive, so it was linked as related evidence rather than opened as a standalone ticket.",
        "Recounted distress-trial subgroup membership from the Fig. 3 trial list and Table 1 classifications and compared with Table 4 counts for all 15 RCTs (standalone script in ticket 3).",
        "Searched the full text for any multiplicity adjustment (Bonferroni/Holm/false-discovery wording); none is reported.",
        "Supplementary Table 6 was not among the extracted tables in the workspace, so subgroup standard errors/CIs from that table could not be checked directly; all submitted calculations therefore use only values printed in the main text, abstract, Table 4 and Figures 3-4.",
    ],
}

OUT.write_text(json.dumps(submission, indent=2, ensure_ascii=False))
print("wrote", OUT)
