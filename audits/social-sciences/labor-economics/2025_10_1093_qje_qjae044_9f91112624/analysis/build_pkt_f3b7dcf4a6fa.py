import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_ba59060284b5/data/papers/10_1093_qje_qjae044_9f91112624")
paper = (ROOT / "parsed/paper.md").read_text(encoding="utf-8")
lines = paper.splitlines()

def quote(start, end=None):
    """Exact verbatim quote from paper.md lines (1-based, inclusive)."""
    if end is None:
        end = start
    q = "\n".join(lines[start-1:end])
    # single-line quotes: strip possible trailing spaces (still substring after strip if line has no trailing content)
    if start == end:
        q = q.strip()
    assert q in paper, f"quote not found lines {start}-{end}: {q!r}"
    return q

def run_script(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        print("SCRIPT FAILED\n", script, "\n", r.stdout, r.stderr)
        raise SystemExit(1)
    return r.stdout.strip()

def anchor(start, end, location, kind):
    return {"exact_quote": quote(start, end), "location": location, "source_kind": kind, "file_path": "parsed/paper.md"}

# ---------------- Scripts (100% standalone, hardcoded numbers) ----------------

script_skill_tenure = '''# Appendix Table A.6 (skill/tenure heterogeneity): Observations 12,295 (skill) vs 8,148 (tenure).
# Appendix A.3.2: tenure specification includes skill-at-AI fixed effects that are time-invariant,
# while the regression also includes agent fixed effects. Demo below (illustrative structure, not paper data):
# 6 agents, each in exactly one of 3 skill groups (2 agents per group). Skill dummies are sums of agent dummies.
skill_n = 12295
tenure_n = 8148
print(f"skill-column N = {skill_n}")
print(f"tenure-column N = {tenure_n}")
print(f"dropped = {skill_n - tenure_n} ({(skill_n - tenure_n) / skill_n * 100:.1f}%)")
print(f"DV mean changes 2.176 -> 2.284; difference = {2.284 - 2.176:.3f}")

def rank(mat):
    m = [row[:] for row in mat]
    rows, cols = len(m), len(m[0])
    r = 0
    for c in range(cols):
        piv = max(range(r, rows), key=lambda i: abs(m[i][c])) if r < rows else None
        if piv is None or abs(m[piv][c]) < 1e-9:
            continue
        m[r], m[piv] = m[piv], m[r]
        pv = m[r][c]
        m[r] = [x / pv for x in m[r]]
        for i in range(rows):
            if i != r and abs(m[i][c]) > 1e-12:
                f = m[i][c]
                m[i] = [a - f * b for a, b in zip(m[i], m[r])]
        r += 1
        if r == rows:
            break
    return r

agent_dummies = [[1.0 if i == j else 0.0 for j in range(6)] for i in range(6)]
skill_dummies = []
for i in range(6):
    row = [0.0, 0.0, 0.0]
    row[i // 2] = 1.0
    skill_dummies.append(row)
combined = [a + s for a, s in zip(agent_dummies, skill_dummies)]
print(f"rank(agent dummies) = {rank(agent_dummies)}")
print(f"rank(agent + skill dummies) = {rank(combined)}")
print("skill dummies add no rank beyond agent dummies: time-invariant skill FE is absorbed by agent FE")'''

script_meanrev = '''# Appendix Table A.6: Q1 (lowest skill) 0.527 (0.049); Q4 0.261 (0.055); Q5 (highest) 0.015 (0.065).
# Section 4.2.3 experience curves: never-treated workers rise from about 1.8 to about 2.5 resolutions/hour with experience alone.
# Appendix Figure A.9 check uses skill terciles, not quintiles.
import math

def p_two_sided(t):
    return math.erfc(abs(t) / math.sqrt(2))

q1, se1 = 0.527, 0.049
q4, se4 = 0.261, 0.055
q5, se5 = 0.015, 0.065
diff = q1 - q5
se_diff = math.sqrt(se1**2 + se5**2)  # independence approximation; covariance not reported
t = diff / se_diff
print(f"Q1-Q5 difference = {diff:.3f}, approx SE (independence) = {se_diff:.4f}, t = {t:.2f}, p = {p_two_sided(t):.3g}")
# Illustrative pooling only: if effects were uniform inside Q4, the top tercile (66.7th-100th percentile)
# spans 13.3 points of Q4 and 20 points of Q5.
top_tercile = (13.333 * q4 + 20.0 * q5) / 33.333
print(f"Q4 effect = {q4:.3f}, Q5 effect = {q5:.3f}")
print(f"illustrative top-tercile pooled effect (uniform within Q4) = {top_tercile:.3f}")
print(f"never-treated raw rise with experience alone: 2.5 - 1.8 = {2.5 - 1.8:.1f} resolutions/hour")
print("raw event-time lines can therefore rise for every tercile even with bounce-back plus experience growth")'''

script_outage = '''# Appendix Table A.8 (chat duration, minutes). Columns: (1) Non-Outage, (2) AI Outages, (3) Outages High Receptivity, (4) Outages Low Receptivity.
# Leads are pre-adoption coefficients (lead10 to lead2, as printed). Lags are post-adoption.
import math

def p_two_sided(t):
    return math.erfc(abs(t) / math.sqrt(2))

non_leads = [(0.684,0.550),(0.549,0.529),(-0.222,0.479),(-0.302,0.470),(0.874,0.463),(0.439,0.389),(0.415,0.336),(0.135,0.305),(-0.146,0.248)]
outage_leads = [(2.085,0.581),(2.126,0.551),(1.410,0.504),(1.267,0.486),(2.204,0.468),(1.444,0.378),(1.052,0.321),(0.343,0.297),(-0.209,0.247)]
high_leads = [(3.391,0.880),(4.056,0.890),(3.239,0.771),(2.354,0.798),(4.081,0.786),(2.953,0.591),(2.222,0.471),(1.314,0.482),(0.723,0.411)]

for name, arr in [("non-outage", non_leads), ("outage pooled", outage_leads), ("outage high-adherence", high_leads)]:
    ts = [c / s for c, s in arr]
    n1 = sum(1 for t in ts if abs(t) > 2.576)
    mean_lead = sum(c for c, s in arr) / len(arr)
    print(f"{name}: mean lead (lead10-lead2) = {mean_lead:.3f} minutes; leads with |t|>2.576: {n1}/9")

outage_lags0_5 = [(-3.471,3.713),(-2.420,3.242),(0.767,3.112),(-2.851,2.663),(-2.423,1.442),(0.838,1.744)]
print("outage pooled lags 0-5:")
for i, (c, s) in enumerate(outage_lags0_5):
    print(f"  lag{i}: coef {c:.3f}, t = {c/s:.2f}, p = {p_two_sided(c/s):.3f}")

high_lags0_5 = [(-5.236,3.732),(-6.699,4.052),(-0.201,3.858),(-2.677,3.915),(-4.011,2.015),(0.695,2.042)]
print("outage high-adherence lags 0-5:")
for i, (c, s) in enumerate(high_lags0_5):
    print(f"  lag{i}: coef {c:.3f}, t = {c/s:.2f}, p = {p_two_sided(c/s):.3f}")

low_lag0 = (9.410, 3.564)
print(f"outage low-adherence lag0: coef {low_lag0[0]:.3f}, t = {low_lag0[0]/low_lag0[1]:.2f}, p = {p_two_sided(low_lag0[0]/low_lag0[1]):.3f}")
print("outage low-adherence lag1 and lag2 are printed as 0.000 with standard error (.) - no t-statistic exists")'''

script_fluency = '''# Appendix A.2.5 validation: native fluency LLM 4.29 vs human 4.22 (diff +0.07, p=0.22, n=100);
# comprehensibility LLM 4.31 vs human 4.40 (diff -0.09, p=0.12, n=100).
# Fluency table (end of paper): pooled effects native 0.250, comprehensibility 0.241.
# Back-calculation uses a normal approximation to the reported two-sided p-values (test type not stated).
from statistics import NormalDist

zcrit = NormalDist().inv_cdf(0.975)
for name, diff_llm_minus_human, p, effect in [
    ("native fluency", 4.29 - 4.22, 0.22, 0.250),
    ("comprehensibility", 4.31 - 4.40, 0.12, 0.241),
]:
    z = NormalDist().inv_cdf(1 - p / 2)
    se = abs(diff_llm_minus_human) / z
    lo = diff_llm_minus_human - zcrit * se
    hi = diff_llm_minus_human + zcrit * se
    print(f"{name}: diff = {diff_llm_minus_human:+.2f}, approx SE = {se:.3f}, approx 95% CI = [{lo:.3f}, {hi:.3f}]")
    print(f"  widest CI endpoint as share of reported effect {effect:.3f}: {max(abs(lo), abs(hi)) / effect * 100:.0f}%")
print("average adherence (share of AI suggestions copied/highly similar) reported in Section 5.1 = 38%")
print("fluency prompt scores only agent-written text, which after AI access includes copied AI wording")'''

script_topic = '''# Appendix Table A.9 topic table: 2,089,995 chats. Appendix Table A.8 non-outage chat table: 2,969,371 chats.
# Appendix A.1 total chats: 3,006,395. Appendix A.2.6 gives both 98% and 85% classification rates.
# Human topic validation (n=100): unanimous 30%, modal 75%, discordant 25%; LLM matches unanimous 87%, modal 66%.
topic_n = 2089995
nonoutage_n = 2969371
total_n = 3006395
print(f"topic N / non-outage N = {topic_n / nonoutage_n * 100:.1f}% (drop {nonoutage_n - topic_n} = {(nonoutage_n-topic_n)/nonoutage_n*100:.1f}%)")
print(f"topic N / total chats = {topic_n / total_n * 100:.1f}%")
for rate in (85, 98):
    expected = rate / 100 * nonoutage_n
    print(f"at {rate}% of non-outage N: expected {expected:.0f}, shortfall vs topic N = {expected - topic_n:.0f}")
print(f"coverage statements differ by {98 - 85} percentage points")
print(f"50 categories + 'other' + 'unsure' = {50 + 2}, not 53 as stated for 'main topics'")
print(f"humans unanimous on only 30% of 100; LLM differs from unanimous label on {100-87}% and from modal label on {100-66}%")'''

scripts = {
    "skill": script_skill_tenure,
    "meanrev": script_meanrev,
    "outage": script_outage,
    "fluency": script_fluency,
    "topic": script_topic,
}
outs = {k: run_script(v) for k, v in scripts.items()}
for k, v in outs.items():
    print(f"\n===== {k} =====\n{v}")

tickets = []

# 1 Skill/tenure isolation + sample drop
tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Skill and tenure heterogeneity are not separated from each other",
    "headline": "The skill-versus-experience comparison does not actually separate skill from experience",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "The paper says its regressions isolate the distinct roles of skill and experience. In fact, the skill analysis controls only for tenure level, and the tenure analysis controls only for skill level at AI access in the same way; neither analysis also allows the AI effect to vary by the other dimension. A control that applies equally before and after AI cannot remove a difference that only appears after AI starts. The tenure column also falls from 12,295 to 8,148 worker-months (a 33.7% drop) with no stated sample restriction, even though the appendix says skill at AI is undefined for never-treated workers. The reported skill and tenure gradients may therefore partly be the same underlying pattern counted twice.",
    "anchors": [
        anchor(582, 582, "Section 4.2.2, closing paragraph on separating skill and experience", "text"),
        anchor(583, 583, "Section 4.2.2, closing paragraph on separating skill and experience", "text"),
        anchor(1142, 1142, "Appendix A.3.1, skill specification controls", "appendix"),
        anchor(1168, 1169, "Appendix A.3.2, tenure specification controls", "appendix"),
        anchor(1175, 1175, "Appendix A.3.2, skill-at-AI availability", "appendix"),
        anchor(2038, 2038, "Appendix Table A.6 notes, columns 1 and 2 controls", "table"),
        anchor(2030, 2032, "Appendix Table A.6, Observations row", "table"),
    ],
    "math_or_logic_trace": "Appendix A.3.1 (skill specification, Equation 2) puts tenure-month fixed effects in Xit as a main effect only; there is no AI-by-tenure interaction. Appendix A.3.2 (tenure specification, Equation 3) puts skill-at-AI fixed effects in Xi as a main effect only; there is no AI-by-skill interaction. The appendix itself calls the skill-at-AI control time-invariant, and the tenure regression also includes agent fixed effects, so that control is absorbed by the agent effects (the script's dummy-matrix rank demo shows skill dummies add no rank beyond agent dummies). Controlling a main effect does not block confounding of a treatment-effect interaction: if the AI effect varies by skill, and skill composition differs across tenure-at-AI groups, the tenure coefficients absorb skill-driven differences, and vice versa. Some correlation is expected because skill is previous-quarter performance (Appendix A.2.2) and Section 4.2.3 shows performance rises with tenure, yet Table A.6 reports no joint skill-by-tenure model and no joint distribution. Separately, Table A.6 Observations fall from 12,295 in the skill column to 8,148 in the tenure column (4,147 fewer, 33.7%, script) and the DV mean changes from 2.176 to 2.284, while the table notes state the controls but no sample restriction; Appendix A.3.2 says skill at AI is not defined for control-group workers, implying the tenure column uses a different comparison sample that is never stated.",
    "verification_script": script_skill_tenure,
    "verification_stdout": outs["skill"],
    "related_flag_ids": []
})

# 2 Mean reversion check
tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Mean-reversion check cannot distinguish bounce-back from a real skill gradient",
    "headline": "The bounce-back check would look the same even if bounce-back were causing the skill pattern",
    "impact_tier": "major",
    "claim_ids": ["C2"],
    "direction": "weakens",
    "summary": "Workers are put into skill groups using their performance just before AI, using the same speed, resolution and satisfaction measures that make up the outcome, and the paper then checks for bounce-back by plotting raw resolutions per hour over time for three broad groups. It argues that because all three lines rise, there is no strong evidence of bounce-back. That check cannot show this: the paper's own experience curves show never-treated workers rising from about 1.8 to 2.5 resolutions per hour with experience alone, so rising raw lines are expected even if a low group bounces back and a high group falls back relative to trend. The three-group plot also pools the fourth quintile (gain 0.261) with the fifth (gain 0.015, not significant), hiding the flat top quintile. The text and appendix also describe the skill window differently (month prior versus previous quarter), which matters for how much short-term noise is in the grouping.",
    "anchors": [
        anchor(948, 949, "Appendix A.2.2, skill index components", "appendix"),
        anchor(955, 955, "Appendix A.2.2, skill quintile timing", "appendix"),
        anchor(536, 536, "Section 4.2.1, skill timing described as month prior", "text"),
        anchor(559, 560, "Section 4.2.1, mean-reversion check conclusion", "text"),
        anchor(2138, 2139, "Appendix Figure A.9 notes, tercile grouping", "appendix"),
        anchor(592, 594, "Section 4.2.3, never-treated experience curve", "text"),
    ],
    "math_or_logic_trace": "Skill groups are formed from pre-AI rankings of average handle time, resolution rate and customer satisfaction (Appendix A.2.2), closely related to the outcome resolutions per hour. Grouping workers by a recent performance average and then comparing their later change is exactly the setting where transitory shocks fade: a worker ranked low partly because of a bad recent spell tends to rebound, and a worker ranked high partly because of a good spell tends to fall back, even with no differential AI effect. Averaging over a quarter reduces but does not remove the transitory component, and Section 4.2.1 instead describes the index as measured in the month prior. The paper's check (Section 4.2.1, Figure A.9) plots raw levels by tercile and reasons that mean reversion would require the top tercile's level to fall. That expectation ignores experience growth documented in the same paper: never-treated workers rise from about 1.8 to about 2.5 resolutions per hour (script: +0.7) with experience alone, so every raw line can rise while low groups still rebound relative to trend and high groups fall back relative to trend. The tercile plot also pools the top two quintiles; with Table A.6 effects Q4 = 0.261 and Q5 = 0.015, an illustrative uniform-within-Q4 top-tercile average is about 0.113 (script), masking the flat Q5. The script also shows the Q1-Q5 gap itself is large (0.512, approx. p < 0.001 treating reported SEs as independent), so this ticket does not claim the whole gradient is bounce-back; it shows the paper's stated check provides no evidence capable of ruling a bounce-back component out. A valid check would compare pre-performance groups with the same classification among never-treated or not-yet-treated workers, adjusting for tenure trends, or use a skill measure lagged well before adoption.",
    "verification_script": script_meanrev,
    "verification_stdout": outs["meanrev"],
    "related_flag_ids": []
})

# 3 Outage
tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Outage learning test fails its pre-AI trend check and early lags do not match the text",
    "headline": "Chats during outages were already getting slower before workers got AI, undermining the learning test",
    "impact_tier": "major",
    "claim_ids": ["C3"],
    "direction": "weakens",
    "summary": "The learning claim rests on chats handled during AI outages after adoption, compared with before adoption. In Appendix Table A.8 those outage samples already show large, statistically strong increases in chat duration before adoption (high-adherence sample: 8 of 9 pre-period estimates significant at the 1% level, averaging +2.70 minutes), whereas the non-outage sample shows none. A test whose 'before' period is already on a different path cannot cleanly identify learning from the 'after' drop. The text also says benefits appear after three months and that high-adherence workers improve rapidly during outages, but pooled outage lag 3 is insignificant and lag 5 is positive, and high-adherence lag 2 is essentially zero. Two low-adherence early lags are printed as 0.000 with no standard error at all. The authors note outages are rare and not necessarily random, but the published learning conclusion goes beyond what this table can support.",
    "anchors": [
        anchor(114, 115, "Section 5 introduction, outage learning claim", "text"),
        anchor(3615, 3615, "Section 5.2, caveat that outages are rare and not necessarily random", "text"),
        anchor(3621, 3622, "Section 5.2, claim that outages after three months are handled faster", "text"),
        anchor(3643, 3643, "Section 5.2, claim of significant rapid declines for high-adherence workers during outages", "text"),
        anchor(2567, 2567, "Appendix Table A.8, low-receptivity lag1 coefficient printed as 0.000", "table"),
        anchor(2571, 2571, "Appendix Table A.8, missing standard error printed as (.)", "table"),
    ],
    "math_or_logic_trace": "Script recomputes t = coefficient/SE (normal approximation) for every lead (lead10-lead2) in Appendix Table A.8. Non-outage leads average +0.271 minutes with 0/9 at |t| > 2.576. Pooled-outage leads average +1.302 minutes with 7/9 at |t| > 2.576, and high-adherence outage leads average +2.704 minutes with 8/9 at |t| > 2.576 (lead9 = 4.056, SE 0.890, in the table). Pre-adoption coefficients this far from zero in exactly the samples used for the learning test mean the before/after contrast is contaminated by differing pre-trends or by which chats/cohorts fall in outage windows. Early post lags also contradict the text timeline (script): pooled outage lag3 = -2.851 (p = 0.284) and lag5 = +0.838 (p = 0.631), so 'after three months' is not supported at lag 3; high-adherence lag2 = -0.201 (p = 0.958) and lag5 = +0.695 (p = 0.734), so 'significant and rapid' does not describe lags 0-5 (lag0 p = 0.161, lag3 p = 0.494). Low-adherence lag0 is actually +9.410 minutes (SE 3.564, p = 0.008), an increase, and low-adherence lag1/lag2 are printed as 0.000 with (.) for the standard error, i.e. dropped/undefined coefficients presented as estimates. The authors' own caveat that outages are not necessarily random (anchored) acknowledges part of this, but the abstract/introduction/conclusion learning claims and the Section 5.2 timeline statements are not supported by the table, and no pre-trend discussion is given.",
    "verification_script": script_outage,
    "verification_stdout": outs["outage"],
    "related_flag_ids": []
})

# 4 Fluency
tickets.append({
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Fluency scores grade assisted output that includes copied AI wording, not unaided worker English",
    "headline": "Fluency scores may be grading the AI's own writing in the worker's messages, not the worker's English",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "Fluency is scored by asking an AI judge to grade only the worker's messages. After AI access, those messages often contain the AI's own suggested wording: adherence means copying the AI text or entering highly similar text, and average adherence is 38%. A higher score can therefore mean the worker sent better-written AI text, not that the worker's own unaided English improved; the paper never separates copied from original writing and does not report fluency during outages, when no suggestions arrive. The check meant to validate the AI judge is also weak: 100 conversations, only average scores compared (4.29 vs 4.22, p = 0.22; 4.31 vs 4.40, p = 0.12), with no agreement or correlation reported. 'Not significantly different' on 100 cases is compatible with judge bias of roughly 0.11 to 0.20 points (script), the same order as the reported 0.24-0.25 effects.",
    "anchors": [
        anchor(635, 635, "Section 5 introduction, claim that AI improves workers' English language skills", "text"),
        anchor(652, 652, "Section 5.1, adherence defined by copying AI text", "text"),
        anchor(1027, 1027, "Appendix A.2.5, fluency prompt scores only agent text", "appendix"),
        anchor(1014, 1014, "Appendix A.2.5, validation sample size", "appendix"),
        anchor(1017, 1019, "Appendix A.2.5, native-fluency validation means and p-value", "appendix"),
        anchor(1036, 1038, "Appendix A.2.5, comprehensibility validation means and p-value", "appendix"),
        anchor(657, 657, "Section 5.1, average adherence rate", "text"),
    ],
    "math_or_logic_trace": "The fluency outcome is an AI judge's score for agent-only text (prompt anchored). Post-access agent text is a mixture of the worker's own writing and AI-suggested wording that the worker copies or closely paraphrases (adherence definition anchored; average adherence 38% anchored). The estimated +0.250 native-fluency and +0.241 comprehensibility effects (fluency table at end of paper) therefore identify an effect on assisted output quality, not on unaided worker skill, unless copied and original text are separated or unaided writing (e.g. during outages) is scored; neither is done. Section 5 instead describes the result as improved worker English language skills (anchored). The validation (anchored) compares only means on n = 100 and reports no case-by-case agreement, correlation, or equivalence bound; errors of opposite sign can cancel in a mean comparison. Script back-calculates from the reported two-sided p-values (normal approximation; the appendix does not state the test): native diff +0.07 has approx. 95% CI [-0.042, 0.182] and comprehensibility diff -0.09 has approx. 95% CI [-0.203, 0.023]. Those intervals include judge biases equal to about 73% and 85% of the reported effects, so the validation cannot rule out differential scoring of AI-polished post-access text of a size comparable to the headline fluency gains. The timing/pre-post mix of the 100 validation conversations is also not stated.",
    "verification_script": script_fluency,
    "verification_stdout": outs["fluency"],
    "related_flag_ids": []
})

# 5 Topic coverage
tickets.append({
    "violation_type": "undisclosed_exclusion",
    "severity": "high",
    "title": "Topic analysis coverage rates and sample loss are internally inconsistent",
    "headline": "The topic study loses about three in ten chats and gives two different coverage rates",
    "impact_tier": "major",
    "claim_ids": ["C5"],
    "direction": "weakens",
    "summary": "Appendix A.2.6 says over 98% of conversations were classified into 53 main topics, then says 85% were classified into a topic category. The topic-frequency table uses 2,089,995 chats, about 70% of the 2,969,371 chats in the non-outage chat-duration table, a loss of roughly 30% that is nowhere reconciled; the specification note describes the dropped unsure/other topics as a 'small number'. Human checking also shows the labels are noisy even on clear cases: the three human judges unanimously agree only 30% of the time, and the AI label differs from their unanimous label 13% of the time (34% against the majority label). If hard-to-classify chats are also rarer or more ambiguous topics, the rarity pattern is built from a selected, mislabelled subset.",
    "anchors": [
        anchor(1053, 1053, "Appendix A.2.6, statement that over 98% were classified into 53 main topics", "appendix"),
        anchor(1081, 1081, "Appendix A.2.6, statement that 85% were classified into a topic category", "appendix"),
        anchor(1216, 1216, "Appendix A.3.4, note dropping unsure/other topics", "appendix"),
        anchor(1086, 1087, "Appendix A.2.6, human unanimous and modal agreement rates", "appendix"),
        anchor(1090, 1092, "Appendix A.2.6, AI label agreement with human labels", "appendix"),
        anchor(2778, 2780, "Appendix Table A.9, Observations row", "table"),
        anchor(1095, 1095, "Appendix A.2.6, ranking topics by frequency", "appendix"),
    ],
    "math_or_logic_trace": "Script hard-codes the reported counts: topic table N = 2,089,995 (Appendix Table A.9, anchored); non-outage chat-duration table N = 2,969,371 (Appendix Table A.8, column 1, the closest chat-level duration sample); total chats = 3,006,395 (Appendix A.1). Topic N is 70.4% of the non-outage N (a 29.6% shortfall) and 69.5% of all chats. At the appendix's own 85% coverage rate one would expect about 2,523,965 chats from the non-outage base (433,970 more than used); at 98% one would expect about 2,909,984 (819,989 more). Different transcript availability could explain part of a gap, but the paper gives no reconciliation, states two coverage rates 13 points apart, counts 50 categories plus 'other' plus 'unsure' (= 52, script) while calling them 53 main topics, and the specification note (anchored) calls the dropped unsure/other topics a 'small number'. Validation (anchored) is on n = 100: humans are unanimous only 30% of the time and fully discordant 25%; the AI label disagrees with the unanimous human label 13% of the time and with the modal label 34% of the time. Topic-frequency quartiles are built from these labels (anchored), so both the unexplained exclusion and label error fall hardest exactly where the claim needs clean measurement - rare, ambiguous topics - weakening the topic-rarity mechanism evidence in C5.",
    "verification_script": script_topic,
    "verification_stdout": outs["topic"],
    "related_flag_ids": []
})

submission = {
    "new_tickets": tickets,
    "clean_audit_summary": None,
    "checks_performed": [
        "Recomputed coefficient/standard-error t-values and star thresholds (normal approximation) for every coefficient in Appendix Tables A.6 (skill/tenure), A.7 (adherence), A.9 (topic frequency) and the language-fluency table, plus all Appendix Table A.8 outage leads/lags: stars matched in all cases except the two outage entries printed as 0.000 with (.) standard errors, which have no t-statistic.",
        "Triaged the forensics sample_drift flag (2,969,371 chats in the outage table vs 6,998 in the pilot appendix table): the two numbers come from different units (chat-level vs agent-month pilot sample), so this flag was dismissed as a unit-of-analysis artifact and no ticket was opened on it.",
        "Checked quintile-average coherence: adherence quintile effects average 0.296 vs the main 0.301 effect, and skill quintile effects average 0.284, both close enough that no arithmetic ticket was warranted; adjacent-quintile differences (e.g. adherence Q1-Q2 and Q3-Q4) are individually insignificant under an independence approximation, but the paper's monotonicity wording describes point estimates, so no separate spin ticket was opened.",
        "Checked the fluency Philippines-vs-US contrast directly (native diff 0.092, approx. t = 3.9; comprehensibility diff 0.100, approx. t = 4.6, independence approximation): the 'larger for Philippines-based workers' direction is supported as stated, and the pooled-vs-split level difference can reflect the different split sample (other-country agents excluded) plus fixed-effect weighting, so the ticket opened on fluency is about copied AI wording and judge validation, not about that sign.",
        "Checked outage subsample arithmetic: high- plus low-receptivity outage samples sum to less than the pooled outage sample because the middle adherence tercile is excluded by design (stated in the table notes), so no ticket was opened on those totals; the outage ticket is based on pre-period leads and early-lag values instead.",
        "Checked topic-frequency patterns against the text: the aggregate pattern is in fact non-monotonic (Q3 largest) and Section 5.3 acknowledges this, and the within-agent pattern is monotonic in point estimates, so no spin ticket was opened on monotonicity alone; the topic ticket is based on the unreconciled coverage rates, sample shortfall and label disagreement.",
        "Verified every EvidenceAnchor exact_quote as a verbatim substring of parsed/paper.md and ran every verification_script standalone (hardcoded numbers only, no local file reads) capturing its stdout into the submission."
    ]
}

out_path = ROOT / "analysis/pkt_f3b7dcf4a6fa_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"\nwrote {out_path} with {len(tickets)} tickets")
