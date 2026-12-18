import json, subprocess, sys, pathlib

ROOT = pathlib.Path("/tmp/apr-swarm-work/paper_c7875356c1da/data/papers/arxiv_2409_11360_55e4258c0b")

script_a = r'''
import math
# Numbers hardcoded from the paper, Findings: Suggestion Modification Behavior,
# and Table 1 participant counts (36 Indians with AI, 29 Americans with AI, 4 tasks each).
ind_mean = 63.5
us_mean = 59.4
ind_sd = 4.2
us_sd = 4.8
B = 100
ind_tasks = 36 * 4
us_tasks = 29 * 4
diff = ind_mean - us_mean
pooled = math.sqrt((ind_sd**2 + us_sd**2) / 2)
d_boot = diff / pooled
t_on_replicates = diff / (pooled * math.sqrt(1 / B + 1 / B))
se_using_boot_sd = math.sqrt(ind_sd**2 + us_sd**2)
z_using_boot_sd = diff / se_using_boot_sd
p_using_boot_sd = math.erfc(abs(z_using_boot_sd) / math.sqrt(2))
p1 = ind_mean / 100
p2 = us_mean / 100
se_prop_pp = 100 * math.sqrt(p1 * (1 - p1) / ind_tasks + p2 * (1 - p2) / us_tasks)
z_prop = diff / se_prop_pp
p_prop = math.erfc(abs(z_prop) / math.sqrt(2))
binary_sd_ind = 100 * math.sqrt(p1 * (1 - p1))
print(f"difference = {diff:.1f} percentage points")
print(f"pooled SD across bootstrap replicates = {pooled:.4f}")
print(f"Cohen d from bootstrap replicates = {d_boot:.4f} (paper reports 0.91)")
print(f"t from treating {B}+{B} bootstrap replicates as data = {t_on_replicates:.4f} (paper reports 6.48, df=198)")
print(f"correct z using bootstrap SDs as standard errors = {z_using_boot_sd:.4f}, two-sided p = {p_using_boot_sd:.4f}")
print(f"two-proportion z at task level (n={ind_tasks} vs {us_tasks}, ignoring clustering) = {z_prop:.4f}, two-sided p = {p_prop:.4f}")
print(f"SD of a binary modified/not task outcome at 63.5% = {binary_sd_ind:.1f} points, not 4.2")
for b in (100, 400, 10000):
    print(f"t_on_replicates if B={b} per cohort = {diff / (pooled * math.sqrt(2 / b)):.2f}")
'''.strip()

script_b = r'''
import math
# Means and DiD interval hardcoded from the paper, Findings: Productivity Derived from AI Suggestions.
ind_no = 278.4
ind_ai = 179.6
us_no = 232.0
us_ai = 161.1
ci_lo = -85.25
ci_hi = 29.58
ind_red = ind_no - ind_ai
us_red = us_no - us_ai
ind_pct = 100 * ind_red / ind_no
us_pct = 100 * us_red / us_no
did = (ind_ai - ind_no) - (us_ai - us_no)
mid = (ci_lo + ci_hi) / 2
half = (ci_hi - ci_lo) / 2
se = half / 1.96
t = mid / se
p = math.erfc(abs(t) / math.sqrt(2))
print(f"Indian reduction = {ind_red:.1f} seconds ({ind_pct:.2f}%)")
print(f"American reduction = {us_red:.1f} seconds ({us_pct:.2f}%)")
print(f"difference-in-differences (India change minus US change) = {did:.2f} seconds")
print(f"reported 95% CI midpoint = {mid:.3f} seconds, half-width = {half:.3f}")
print(f"CI includes zero = {ci_lo < 0 < ci_hi}")
print(f"approximate z from CI = {t:.4f}, two-sided p approx = {p:.4f} (paper reports p=0.34)")
print("productivity Cliff magnitudes hardcoded from text: Indians 0.48 vs Americans 0.33")
'''.strip()

script_c = r'''
import math
# Table 1 participant counts hardcoded: Indian No AI 24, American No AI 29,
# Indian AI 36, American AI 29. Each participant completed 4 tasks.
def cliff(U, n1, n2):
    return 2 * U / (n1 * n2) - 1
ind_no_tasks = 24 * 4
us_no_tasks = 29 * 4
ind_ai_tasks = 36 * 4
us_ai_tasks = 29 * 4
print(f"task counts: Indian No AI={ind_no_tasks}, American No AI={us_no_tasks}, Indian AI={ind_ai_tasks}, American AI={us_ai_tasks}")
print(f"AI reliance Cliff from U=10614 at task level (144x116) = {cliff(10614, 144, 116):.4f} (paper reports 0.27)")
print(f"acceptance Cliff from U=10748 at task level (144x116) = {cliff(10748, 144, 116):.4f} (paper reports 0.29)")
print(f"Indian duration Cliff from U=10356 at task level (96x144) = {cliff(10356, 96, 144):.4f} (paper reports 0.5)")
print(f"American duration Cliff from U=8936 at task level (116x116) = {cliff(8936, 116, 116):.4f} (paper reports 0.33)")
print(f"reliance Cliff if U=10614 were participant-level (36x29) = {cliff(10614, 36, 29):.4f}, which is impossible because Cliff delta must lie in [-1, 1]")
se_reported_did = ((29.58 - (-85.25)) / 2) / 1.96
se_task_did = math.sqrt(134.5**2 / 96 + 105.8**2 / 144 + 240.1**2 / 116 + 117.7**2 / 116)
print(f"DiD SE implied by reported CI = {se_reported_did:.4f} seconds")
print(f"DiD SE from reported SDs at task counts = {se_task_did:.4f} seconds")
print("Random assignment was at participant level and each participant contributed 4 tasks,")
print("so the task rows are repeated measures from 118 people, not 472 independent units.")
'''.strip()

script_d = r'''
import math
# Acceptance means and per-suggestion result hardcoded from the paper,
# Findings: Engagement with AI Suggestions and Productivity Derived from AI Suggestions.
ind_accept_pct = 25.0
us_accept_pct = 19.0
U = 5424.0
D = -0.27
ratio_accepted = ind_accept_pct / us_accept_pct
inv_ratio = us_accept_pct / ind_accept_pct
implied_product = 2 * U / (D + 1)
full_product = 144 * 116
print(f"reported acceptance ratio Indian/American = {ratio_accepted:.4f}")
print(f"if total productivity were equal, productivity-per-accepted-suggestion ratio from the denominator alone = {inv_ratio:.4f}")
print(f"implied n1*n2 from U=5424 and D=-0.27 (both rounded) = {implied_product:.1f}")
print(f"full AI essay product 144x116 = {full_product}")
print(f"implied/full product = {implied_product / full_product:.4f}, showing a subset was analysed")
for accepted in (0, 1, 7):
    try:
        value = 1.0 / accepted
        print(f"accepted={accepted}: 1/accepted = {value:.4f}")
    except ZeroDivisionError:
        print(f"accepted={accepted}: productivity/accepted is undefined (division by zero)")
print("The paper limits this analysis to essays accepting up to seven suggestions and notes")
print("that Indians continue above seven more than Americans, but gives no retained counts")
print("and does not state how zero-accepted essays were handled.")
'''.strip()

def run(script):
    p = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    print("STDOUT:\n" + p.stdout)
    if p.returncode != 0:
        print("STDERR:\n" + p.stderr)
        raise SystemExit(p.returncode)
    return p.stdout.strip()

out_a, out_b, out_c, out_d = run(script_a), run(script_b), run(script_c), run(script_d)

tickets = [
  {
    "violation_type": "statcheck_decision_error",
    "severity": "high",
    "title": "Suggestion-modification significance comes from testing bootstrap replicates",
    "headline": "The test for editing AI text treats 200 computer resamples as if they were real observations",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": "To produce each distribution, we conducted a bootstrap sampling procedure over 100 iterations.", "location": "Findings, Suggestion Modification Behavior", "source_kind": "text"},
      {"exact_quote": "On average, Indian participants modified suggestions in $63.5%$ of the tasks ($SD=4.2$) whereas American participants modified suggestions in $59.4%$ of the tasks ($SD=4.8$).", "location": "Findings, Suggestion Modification Behavior", "source_kind": "text"},
      {"exact_quote": "A t-test revealed that this difference was significant, $t(198) = 6.48$, $p < 0.001$, with a large effect size (Cohen's d was $0.91$).", "location": "Findings, Suggestion Modification Behavior", "source_kind": "text"}
    ],
    "summary": "The paper says Indians modified a suggestion in 63.5% of tasks and Americans in 59.4%, then reports this 4.1-point gap as highly significant with a large effect. But those summaries come from 100 bootstrap resamples per cohort, and the reported t(198) is exactly the test you get by treating those 100+100 resampled percentages as if they were 200 real observations. When the same gap is judged against the actual task counts from Table 1 (144 Indian AI essays and 116 American AI essays), or against the bootstrap spreads themselves as standard errors, the gap is only about 0.6 to 0.7 standard errors (p about 0.50), not p<0.001. The claimed large effect size of 0.91 is also an artifact: it divides the 4.1-point gap by the spread of bootstrap averages (about 4.5 points), not by the spread of real task outcomes, which for a yes/no per-task outcome at about 64% would be about 48 points.",
    "math_or_logic_trace": "Difference = 63.5-59.4 = 4.1 points. Pooled bootstrap-replicate SD = sqrt((4.2^2+4.8^2)/2)=4.51, so d=4.1/4.51=0.91 and t on 100+100 replicates = 4.1/(4.51*sqrt(2/100))=6.43 (6.48 with unrounded inputs; df=198=100+100-2). This t grows with the arbitrary number of replicates B (t proportional to sqrt(B): B=100 gives 6.43, B=10000 gives about 64.3), proving it measures computing effort, not sample evidence. Correctly using the bootstrap SDs as standard errors gives z=4.1/sqrt(4.2^2+4.8^2)=0.64, p=0.52. A two-proportion test using Table 1 task counts (36x4=144 vs 29x4=116, still ignoring within-person clustering, so favorable to the paper) gives SE=6.07 points, z=0.68, p=0.50, Cohen's h=0.08. Hence the modification-frequency claim and its large effect size are unsupported.",
    "verification_script": script_a,
    "verification_stdout": out_a
  },
  {
    "violation_type": "non_significant_spin",
    "severity": "high",
    "title": "Greater American efficiency gains contradict the paper's own difference-in-differences result",
    "headline": "The paper claims larger gains for Americans, but its own overall comparison shows no significant difference",
    "impact_tier": "critical",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": "Our analysis reveals that AI provided greater efficiency gains for Americans compared to Indians.", "location": "Abstract", "source_kind": "text"},
      {"exact_quote": "For Indians, the mean task completion time decreased from $278.4$ seconds without AI ($SD=134.5$) to $179.6$ seconds with AI ($SD=105.8$), representing a 35% decrease", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"},
      {"exact_quote": "Similarly, Americans experienced a decrease, from $232.0$ seconds without AI (SD=$240.1$) to $161.1$ seconds with AI ($SD=117.7$), a 30% decrease", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"},
      {"exact_quote": "While descriptively it seemed that Indians gained slightly more from AI (35% decrease vs 30% for Americans), a Difference-in-Difference analysis using an Ordinary Least Squares (OLS) regression model showed that the reduction in duration was similar in both cohorts ($p=0.34$, 95% CI=$[-85.25, 29.58]$).", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"},
      {"exact_quote": "However, the effect size was larger for Indians (Cliff's $D = -0.48$ compared to $D = -0.33$ for Americans), suggesting a slightly higher productivity gain for Indians.", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"}
    ],
    "summary": "The abstract (and the introduction, contributions and discussion in similar unqualified words) states that AI gave greater efficiency or productivity gains to Americans. The paper's own overall-gain numbers say the opposite descriptively and show no significant difference formally. Indian completion time fell by 98.8 seconds (35.5%) versus 70.9 seconds (30.6%) for Americans, and the words-per-second effect magnitude was larger for Indians (0.48) than Americans (0.33). The difference-in-differences estimate has midpoint about -27.8 seconds (India's change minus America's change, i.e. favoring Indians) with a 95% interval from -85.25 to 29.58 and p=0.34, so it includes zero and also includes sizable differences in both directions. A non-significant, wrong-signed-for-the-abstract estimate cannot support an unqualified claim of greater American gains. The only result favoring Americans is the separate productivity-per-suggestion ratio, which is a different metric (see the per-suggestion ticket); it does not rescue the unqualified overall-gains statement.",
    "math_or_logic_trace": "Indian reduction: 278.4-179.6=98.8s, 98.8/278.4=35.49%. American reduction: 232.0-161.1=70.9s, 70.9/232.0=30.56%. Difference-in-differences in seconds: (179.6-278.4)-(161.1-232.0)=-98.8-(-70.9)=-27.9s; the reported CI midpoint is (-85.25+29.58)/2=-27.835s, matching. Half-width=(29.58+85.25)/2=57.415, SE approx 57.415/1.96=29.29, z=-0.95, p approx 0.34 as reported. Since the sign favors a larger Indian reduction and the interval covers zero, the data do not establish greater American overall efficiency gains; the abstract statement reverses the point estimate and ignores non-significance. The text's own words-per-second magnitudes (0.48 Indian vs 0.33 American) point the same way.",
    "verification_script": script_b,
    "verification_stdout": out_b
  },
  {
    "violation_type": "identification_flaw",
    "severity": "high",
    "title": "Engagement and duration tests treat repeated tasks from the same participant as independent",
    "headline": "The tests count four essays from each person as if they were four different people",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": r"Participants from both cultures were randomly assigned to complete writing tasks with or without AI suggestions, resulting in a standard $2\times2$ between-subjects study design.", "location": "Methodology, Experiment Design", "source_kind": "text"},
      {"exact_quote": "Each participant was required to complete four writing tasks in English.", "location": "Methodology, Writing Tasks", "source_kind": "text"},
      {"exact_quote": r"| \multirow{2}{*}{Treatment} | Indians writing with AI | 36 |", "location": "Table 1, Four experimental groups in our study", "source_kind": "text"},
      {"exact_quote": "The Mann-Whitney U test revealed that this difference was statistically significant ($U = 10614.0$, $p < 0.001$) with a small effect size (Cliff's delta $D = 0.27$).", "location": "Findings, Engagement with AI Suggestions", "source_kind": "text"},
      {"exact_quote": "The Mann-Whitney U test confirmed that this difference was statistically significant ($U = 10748.0$, $p < 0.001$) with a small effect size (Cliff's $D = 0.29$).", "location": "Findings, Engagement with AI Suggestions", "source_kind": "text"}
    ],
    "summary": "People were randomized once (36 Indians and 29 Americans to AI; 24 and 29 to No AI in Table 1) and each person wrote four essays. Yet the reported Mann-Whitney statistics for AI reliance, acceptance and completion time are computed on essays, not people: each reported Cliff's delta matches the U statistic multiplied through using essay counts (144 vs 116 AI essays; 96 vs 144 and 116 vs 116 for duration) to two decimal places, while a participant-level reading would make the reliance value impossible (greater than 1). Essays from the same person share that person's typing speed, English fluency and willingness to use AI, so they are not independent. Treating 260 AI essays (and 472 essays overall) as independent inflates the effective sample up to fourfold and makes the p<0.001 labels, and the task-level duration comparison behind the difference-in-differences interval, anti-conservative. No participant-level aggregation, clustered standard errors, or mixed model is reported for these C1 tests, and no replication data are supplied to re-run them, so the stated precision is not established even though the essay-level averages themselves are as reported.",
    "math_or_logic_trace": "Cliff's delta = 2U/(n1*n2)-1 for the group whose U is reported. Reliance: 2*10614/(144*116)-1=0.271 (reported 0.27). Acceptance: 2*10748/(144*116)-1=0.287 (reported 0.29). Indian duration: 2*10356/(96*144)-1=0.498 (reported 0.5). American duration: 2*8936/(116*116)-1=0.328 (reported 0.33). At participant level the reliance calculation would be 2*10614/(36*29)-1=19.3, outside the possible [-1,1] range, proving the essay is the unit used. The DiD standard error implied by the reported interval is 29.29s, closely matching the 29.71s obtained from the reported SDs at task counts (96, 144, 116, 116), corroborating a task-level analysis. With 4 correlated tasks per randomized participant, valid inference needs participant-level summaries or clustering; neither is reported.",
    "verification_script": script_c,
    "verification_stdout": out_c
  },
  {
    "violation_type": "undisclosed_exclusion",
    "severity": "medium",
    "title": "Productivity-per-suggestion analysis conditions on a post-treatment cap with undisclosed zero handling",
    "headline": "The per-suggestion comparison drops essays unevenly and does not say how zero-accepted essays were handled",
    "impact_tier": "major",
    "claim_ids": ["C1"],
    "direction": "weakens",
    "anchors": [
      {"exact_quote": "we calculated the productivity derived per suggestion by normalizing the productivity by the number of suggestions accepted", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"},
      {"exact_quote": "we limited this analysis to essays where participants accepted up to seven suggestions", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"},
      {"exact_quote": "Very few Americans accept more than seven suggestions in a task, whereas Indians continue to accept more, making comparisons unreliable.", "location": "Findings, Productivity Derived from AI Suggestions, footnote to the per-suggestion analysis", "source_kind": "text"},
      {"exact_quote": r"Figure \ref{fig:productivity_metrics}(c) confirms our hypothesis that Indians derived significantly less productivity per suggestion compared to Americans ($U=5424.0$, $p < 0.001$, $D=-0.27$).", "location": "Findings, Productivity Derived from AI Suggestions", "source_kind": "text"}
    ],
    "summary": "The one result favoring Americans divides total productivity (words per second) by the number of suggestions a person chose to accept, then keeps only essays accepting up to seven suggestions. The number accepted is itself an outcome that differs by cohort (mean acceptance 25% for Indians vs 19% for Americans), so conditioning on it selects different subsets of Indian and American essays; the paper's own footnote says Indians continue above seven while very few Americans do, but it never reports how many essays were removed from each cohort. The formula also breaks down at zero accepted suggestions (division by zero), and 'up to seven' read literally includes zero, so the handling of zero-accepted essays is undisclosed. Separately, the ratio is partly mechanical: at equal total productivity, a cohort accepting 25/19=1.32 times as many suggestions automatically scores 19/25=0.76 per accepted suggestion. Back-solving from the reported U and delta implies the analysed product of group sizes (about 14,860) is below the full AI-essay product (144x116=16,704), confirming a subset was used without reported counts. This selected, partly tautological ratio therefore cannot by itself establish that Americans derived genuinely greater value from each suggestion.",
    "math_or_logic_trace": "Denominator effect: with acceptance means 25% vs 19%, accepted-count ratio at equal suggestions shown = 25/19=1.316; if total productivity were identical, per-accepted-suggestion productivity for Indians would be 19/25=0.76 of Americans from the denominator alone. Subset size: D=2U/(n1*n2)-1 with U=5424 and D=-0.27 gives n1*n2=2*5424/0.73=14,860 (approximate because both are rounded), versus 16,704 for all 260 AI essays, so essays were excluded. At accepted=0 the defined ratio productivity/0 is undefined, yet the stated rule 'up to seven' does not state a positive lower bound or the number excluded at either end. Because acceptance is post-treatment and differs by cohort (the footnote concedes differential counts above seven), the comparison is a selected-subset estimand, not a like-for-like causal value per suggestion.",
    "verification_script": script_d,
    "verification_stdout": out_d
  }
]

submission = {
  "new_tickets": tickets,
  "clean_audit_summary": None,
  "checks_performed": [
    "Triaged the forensics sample-size flag (118 to 24) and dismissed it as a false positive: 24 is the Indian No-AI subgroup in Table 1, and the four groups sum to the stated 118 participants (24+29+36+29), so there is no unexplained attrition.",
    "Recomputed Cliff's delta from every Mann-Whitney U reported for claim C1 (AI reliance, acceptance, Indian and American completion time) using Table 1 participant counts multiplied by four tasks; all match the reported deltas at task level, which is the basis for the unit-of-analysis ticket.",
    "Recomputed absolute and percentage completion-time reductions (Indians 98.8s/35.49%, Americans 70.9s/30.56%) and recovered the difference-in-differences midpoint (-27.835s), SE (about 29.3s) and p=0.34 from the reported 95% interval [-85.25, 29.58].",
    "Recomputed the modification-test effect size and t statistic from the reported means and SDs (63.5%/4.2 vs 59.4%/4.8, 100 bootstrap iterations per cohort) and compared them with a two-proportion calculation at the Table 1 task counts (144 vs 116).",
    "Checked the pooled acceptance total (1,476 accepted of 12,015 shown = 12.3%) against the reported per-task acceptance means (25% Indian, 19% American); without per-task shown counts this mean-of-ratios versus pooled-rate gap cannot be proven to be an error, so it was not ticketed.",
    "Back-solved the implied group-size product for the productivity-per-suggestion test from U=5424.0 and D=-0.27 and compared it with the full AI-essay product 144x116 to confirm a subset analysis.",
    "Inspected Table 1 group counts and Table 4 top-suggestion trigrams; Table 4 contains no counts behind the C1 statistics, so no Table 4 arithmetic ticket was opened.",
    "Confirmed that no replication data or code are included in the workspace, so participant-level clustered reanalysis of the engagement and duration tests cannot be performed from supplied materials; this limitation is reflected in the wording of the unit-of-analysis ticket."
  ]
}

out_path = ROOT / "analysis" / "pkt_b35649866948_submission.json"
out_path.write_text(json.dumps(submission, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Wrote {out_path} with {len(tickets)} tickets")
