import json, subprocess, sys, pathlib
root = pathlib.Path("/tmp/apr-swarm-work/paper_9be6e886a18c/data/papers/10_3386_w31161_20bdd1e25d")
lines = (root/"parsed/paper.md").read_text().splitlines()
def rows(a,b):
    return "\n".join(lines[a-1:b])

script1 = """# Appendix Table A.8: lead10-lead2 coefficients (minutes) and standard errors.
# Numbers are transcribed directly from Appendix Table A.8; t = coefficient / standard error.
non_outage = [(0.684, 0.550), (0.549, 0.529), (-0.222, 0.479), (-0.302, 0.470), (0.874, 0.463), (0.439, 0.389), (0.415, 0.336), (0.135, 0.305), (-0.146, 0.248)]
outage = [(2.085, 0.581), (2.126, 0.551), (1.410, 0.504), (1.267, 0.486), (2.204, 0.468), (1.444, 0.378), (1.052, 0.321), (0.343, 0.297), (-0.209, 0.247)]
high_receptivity = [(3.391, 0.880), (4.056, 0.890), (3.239, 0.771), (2.354, 0.798), (4.081, 0.786), (2.953, 0.591), (2.222, 0.471), (1.314, 0.482), (0.723, 0.411)]
for name, vals in [("non_outage", non_outage), ("outage", outage), ("high_receptivity", high_receptivity)]:
    ts = [b / se for b, se in vals]
    sig = sum(1 for t in ts if abs(t) > 1.96)
    mean_lead = sum(b for b, se in vals) / len(vals)
    print(f"{name}: significant_at_5pct={sig}/9 mean_lead_minutes={mean_lead:.3f} t_range=[{min(ts):.2f}, {max(ts):.2f}]")
"""

script2 = """# Appendix Table A.8: lag0-lag12 coefficients (minutes) and standard errors, transcribed directly from the table.
# t = coefficient / standard error. Low receptivity lag1 and lag2 are reported as 0.000 (.) in the table.
outage = [(-3.471, 3.713), (-2.420, 3.242), (0.767, 3.112), (-2.851, 2.663), (-2.423, 1.442), (0.838, 1.744), (-7.799, 1.836), (-8.494, 1.635), (-4.672, 2.647), (-8.705, 1.660), (-4.386, 1.720), (-2.779, 1.380), (-1.966, 3.003)]
high = [(-5.236, 3.732), (-6.699, 4.052), (-0.201, 3.858), (-2.677, 3.915), (-4.011, 2.015), (0.695, 2.042), (-8.574, 2.168), (-9.532, 1.687), (-2.163, 2.471), (-8.842, 1.930), (-4.486, 2.040), (-6.857, 3.252), (-4.630, 4.248)]
low = [(9.410, 3.564), None, None, (6.005, 4.099), (4.851, 3.663), (7.871, 5.904), (-2.303, 3.167), (-2.161, 3.209), (-8.059, 3.023), (0.318, 5.166), (-0.233, 4.273), (0.539, 4.003), (-8.939, 3.510)]
def t(pair):
    return pair[0] / pair[1]
print(f"outage lag3 t={t(outage[3]):.2f} lag4 t={t(outage[4]):.2f} lag5 t={t(outage[5]):.2f}")
print(f"high_receptivity lags not significant at 5pct: {sum(1 for b, s in high if abs(b / s) <= 1.96)}/13")
print(f"low_receptivity lag0 t={t(low[0]):.2f} lag8 t={t(low[8]):.2f} lag12 t={t(low[12]):.2f}")
print("low_receptivity lag1 and lag2 reported as: 0.000 (.)")
"""

script3 = """# Appendix A.2.6 gives two coverage statements for the same topic assignment: over 98% into 53 topics,
# and 85% into a topic category (with 50 categories named elsewhere in the same passage).
# Total conversations stated in Appendix A.1: 3,006,395.
total_chats = 3006395
at_98pct = 0.98 * total_chats
at_85pct = 0.85 * total_chats
print(f"chats_at_98pct={at_98pct:.0f} chats_at_85pct={at_85pct:.0f} difference={at_98pct - at_85pct:.0f}")
print(f"percentage_point_gap={98 - 85} category_count_difference={53 - 50}")
"""

script4 = """# Appendix A.2.5 language-score validation: only the two sample means and a p-value for their difference are reported (n=100 chats each).
checks = [("native_fluency", 4.29, 4.22, 0.22), ("comprehensibility", 4.31, 4.40, 0.12)]
for name, llm_mean, human_mean, p_value in checks:
    print(f"{name}: llm_mean={llm_mean} human_mean={human_mean} mean_difference={llm_mean - human_mean:.2f} reported_p={p_value} n=100")
# Illustrative arithmetic only (not the paper's data): equal means can coexist with large chat-by-chat disagreement.
human_scores = [1, 5]
llm_scores = [5, 1]
print(f"illustrative_equal_mean_example: human_mean={sum(human_scores)/2} llm_mean={sum(llm_scores)/2} mean_absolute_chat_difference={sum(abs(a-b) for a, b in zip(llm_scores, human_scores))/2}")
"""

def run(script):
    r = subprocess.run([sys.executable, "-c", script], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    return r.stdout

tickets = [
 {
  "violation_type": "identification_flaw",
  "severity": "high",
  "title": "Appendix Table A.8 outage samples show systematic pre-adoption differences",
  "headline": "Chats during outages already looked different before workers received the assistant",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "The paper presents faster chats during later outages as evidence that workers durably learned from the assistant. But in Appendix Table A.8, the outage samples already differ from the baseline well before adoption: 7 of the 9 pre-adoption coefficients for all outage chats, and 8 of the 9 for the most receptive workers, are positive and statistically significant, averaging about +1.3 and +2.7 minutes. The comparable non-outage sample has no significant pre-adoption coefficients. The authors do note that outage chats may differ in type, but a systematic pre-period gap of this size means the outage comparison does not cleanly isolate learning after adoption.",
  "anchors": [
    {"exact_quote": "leads to durable changes in worker skills. We find that workers exposed to AI recommendations", "location": "Section 5.2 Worker Learning, opening discussion of outage evidence", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": "continue to perform better during outages, and this effect is greater after more exposure and for", "location": "Section 5.2 Worker Learning, outage-evidence summary", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": rows(3227,3231), "location": "Appendix Table A.8, lead9 row: non-outage, outage, high-receptivity and low-receptivity columns", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": rows(3242,3246), "location": "Appendix Table A.8, lead6 row: non-outage, outage, high-receptivity and low-receptivity columns", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": "We first note that our estimates are noisy and their", "location": "Appendix discussion of Figure 6 outage panels, caveat on outage estimates", "source_kind": "appendix", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "For lead10-lead2 in Appendix Table A.8, t = coefficient/SE exceeds 1.96 in magnitude for 0/9 non-outage coefficients (mean lead +0.270 minutes), 7/9 outage coefficients (mean +1.302 minutes, t-range -0.85 to 4.71), and 8/9 high-receptivity outage coefficients (mean +2.704 minutes, t-range 1.76 to 5.19). A comparison whose pre-period already moves systematically cannot be read as a clean post-adoption learning effect without addressing that gap; the appendix caveat about non-random outage chat mix does not remove the reported pre-period pattern.",
  "verification_script": script1,
  "verification_stdout": run(script1),
  "related_flag_ids": []
 },
 {
  "violation_type": "non_significant_spin",
  "severity": "high",
  "title": "Appendix Table A.8 lag pattern does not support the stated three-month and high-versus-low receptivity timeline",
  "headline": "The outage results do not steadily grow as the paper describes",
  "impact_tier": "major",
  "claim_ids": ["C3"],
  "direction": "weakens",
  "summary": "The text says workers handle chats faster once an outage occurs after about three months of exposure, that highly receptive workers see significant and rapid declines during outages, and that less receptive workers see no reduction even after prolonged access. Appendix Table A.8 does not show that clean pattern: at lags 3-5 for all outage chats the estimates are not significant at the 5% level and lag 5 is positive; 7 of the 13 high-receptivity lag estimates are not significant at 5%; and among low-receptivity workers lag 0 is significantly positive (+9.410 minutes, chats slower) while lags 8 and 12 are significantly negative. Lags 1-2 for that group are reported only as 0.000 with no standard error. The durable-learning timeline is therefore presented more steadily and more sharply than the table supports.",
  "anchors": [
    {"exact_quote": "the chat much more quickly than their pre-adoption baseline. Yet, if an outage occurs after three", "location": "Appendix discussion of Figure 6 Panel B, three-month outage claim", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "Panel C reveals that workers with high initial adherence to AI recommendations experience", "location": "Appendix discussion of Figure 6 Panel C, high-receptivity claim", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "significant and rapid declines in chat processing times, even during outages, relative to their pre-adoption baseline.", "location": "Appendix discussion of Figure 6 Panel C, high-receptivity claim", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "deviate from AI suggestions; they see no reduction in chat times during outage periods, even after", "location": "Appendix discussion of Figure 6 Panel D, low-receptivity claim", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": rows(3282,3286), "location": "Appendix Table A.8, lag3 row", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": rows(3267,3271), "location": "Appendix Table A.8, lag0 row, including low-receptivity column", "source_kind": "table", "file_path": "parsed/paper.md"},
    {"exact_quote": rows(3327,3331), "location": "Appendix Table A.8, lag12 row, including low-receptivity column", "source_kind": "table", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "From Appendix Table A.8 coefficients divided by their standard errors: pooled outage lag3 t=-1.07, lag4 t=-1.68, lag5 t=+0.48, so the stated three-month benefit is not significant at 5% at the three-month lag and is not sustained at lag 5. High-receptivity lags are not significant at 5% in 7 of 13 lags. Low-receptivity lag0 is +9.410 (t=+2.64), lag8 is -8.059 (t=-2.67) and lag12 is -8.939 (t=-2.55), contradicting a blanket no-reduction statement; lag1-lag2 in that column are printed as 0.000 (.) rather than estimated effects.",
  "verification_script": script2,
  "verification_stdout": run(script2),
  "related_flag_ids": []
 },
 {
  "violation_type": "other",
  "severity": "medium",
  "title": "Appendix A.2.6 states conflicting topic-assignment coverage and category counts",
  "headline": "The paper states two different shares of chats assigned to a topic",
  "impact_tier": "minor",
  "claim_ids": ["C4"],
  "direction": "weakens",
  "summary": "Appendix A.2.6 first says conversations were classified into one of 53 main topics for over 98% of chats, using a list of no more than 50 categories. A few paragraphs later the same appendix says 85% of all conversations were classified into a topic category. Those cannot both describe the final topic assignment used for the topic-rarity results, and the 13-percentage-point gap is large: applied to the stated 3,006,395 conversations it is roughly 391,000 chats whose inclusion status is unclear. Chats classed as unsure or other are dropped from the topic regressions, so readers cannot tell from the text whether about 2% or about 15% were excluded on that basis.",
  "anchors": [
    {"exact_quote": "topics into no more than 50 categories that describe the subject matter of the conversation.", "location": "Appendix A.2.6 Conversation Topic, topic-category construction", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "we classify over 98% of conversations into one of 53 main topics.", "location": "Appendix A.2.6 Conversation Topic, coverage statement", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "All together, we are able to classify 85% of all conversations into a topic category.", "location": "Appendix A.2.6 Conversation Topic, later coverage statement", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "We begin with 3,006,395 chat conversations conducted by agents employed at our data firm over", "location": "Appendix A.1 Sample Construction, starting chat count", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "drop the small number of topics that are classified as unsure or", "location": "Appendix A.3.4 Heterogeneity by Chat Topic, exclusion of unsure/other chats", "source_kind": "appendix", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "98% of 3,006,395 is 2,946,267 chats and 85% is 2,555,436 chats, a difference of 390,831 chats (13 percentage points), before considering that the first statement says over 98%. The same passage also names both 50 categories and 53 main topics, a difference of 3 categories. Because unsure/other chats are dropped in Appendix Table A.9, this reporting conflict leaves the excluded share for the topic analysis undefined in the text; it does not by itself show the Table A.9 coefficients are wrong.",
  "verification_script": script3,
  "verification_stdout": run(script3),
  "related_flag_ids": []
 },
 {
  "violation_type": "other",
  "severity": "medium",
  "title": "Language-score validation in Appendix A.2.5 reports only average-score differences on 100 chats",
  "headline": "The writing-quality scores were checked only by their averages",
  "impact_tier": "minor",
  "claim_ids": [],
  "direction": "weakens",
  "summary": "For the machine-scored English fluency and comprehensibility measures, Appendix A.2.5 validates the scorer by comparing average scores on 100 chats: 4.29 versus 4.22 for native fluency (p=0.22) and 4.31 versus 4.40 for comprehensibility (p=0.12). No chat-by-chat agreement, correlation, typical error size, or human-versus-human agreement is reported for these scores. Equal averages do not establish that the scorer is accurate for individual conversations, so the reported check cannot by itself support treating the machine scores as reliable measures of each worker's writing.",
  "anchors": [
    {"exact_quote": "we also show that AI assistance improves workers’ English language skills, with the", "location": "Section 5 introduction, language-skills summary", "source_kind": "text", "file_path": "parsed/paper.md"},
    {"exact_quote": "To validate the LLM’s scores, we had two independent human reviewers evaluate 100 randomly", "location": "Appendix A.2.5 Language Comprehensibility and Fluency, validation exercise", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "The mean score given by the LLM was 4.29, while the average score from the human", "location": "Appendix A.2.5, native-fluency validation means", "source_kind": "appendix", "file_path": "parsed/paper.md"},
    {"exact_quote": "evaluators was 4.22. The difference between these scores was not statistically significant, with a", "location": "Appendix A.2.5, native-fluency validation significance statement", "source_kind": "appendix", "file_path": "parsed/paper.md"}
  ],
  "math_or_logic_trace": "The reported validation numbers are differences in sample means: 4.29-4.22=+0.07 (p=0.22) and 4.31-4.40=-0.09 (p=0.12), each on n=100. A test of a mean difference is not a measure of per-chat agreement: as the script's illustrative example shows, human scores [1,5] and machine scores [5,1] have identical means (3.0) yet mean absolute chat-by-chat disagreement of 4.0 points on the 1-5 scale. The paper reports no agreement statistic that would rule out this kind of per-chat error; this ticket concerns the sufficiency of the reported validation, not a claim that the scorer's averages are wrong.",
  "verification_script": script4,
  "verification_stdout": run(script4),
  "related_flag_ids": []
 }
]

submission = {
 "new_tickets": tickets,
 "clean_audit_summary": None,
 "checks_performed": [
  "Recomputed coefficient divided by standard error and checked significance stars for Appendix Tables A.7, A.8 and A.9 and for the language fluency table; stars in the adherence, topic and language tables match their coefficients and standard errors, and no ticket was opened on those point estimates.",
  "Checked the adherence gradient in Appendix Table A.7: point estimates rise monotonically from 0.213 to 0.432 resolutions per hour, with model controls and sample size as stated; because the paper itself flags selection into adherence, no separate adherence-causality ticket was opened.",
  "Checked Appendix Table A.9 topic-frequency patterns, including the non-monotonic overall-frequency pattern (-0.107, -0.115, -0.136, -0.118) and the within-agent pattern (-0.100, -0.103, -0.119, -0.142), and their log-point to percentage conversions; the ticket opened concerns only the conflicting coverage statements for topic assignment.",
  "Checked the language fluency table's United States versus Philippines estimates and standard errors, and the sample change from 12,772 to 11,271 observations between the pooled and split columns; all reported effects are far from zero relative to their standard errors, and no ticket was opened on those estimates.",
  "Triaged the deterministic sample-size flag comparing the outage chat-level table with the pilot agent-month table and dismissed it as a false positive: the two tables use different units of observation (individual chats versus agent-months), so the large count difference is not sample loss within either analysis.",
  "Checked Appendix Table A.8 column sample sizes (2,969,371; 1,829,527; 1,220,852; 323,810) against its notes, which describe top- and bottom-tercile receptivity subsamples, so the middle group is excluded by design; no ticket was opened on the column-count sum."
 ]
}

out = root/"analysis/pkt_f46150dc70f5_submission.json"
out.write_text(json.dumps(submission, ensure_ascii=False, indent=2)+"\n")
# verify anchors are exact substrings
paper = (root/"parsed/paper.md").read_text()
for t in tickets:
    for a in t["anchors"]:
        assert a["exact_quote"] in paper, a["exact_quote"][:80]
    print(t["title"], "| anchors ok | stdout:")
    print(t["verification_stdout"], end="")
print("wrote", out)
